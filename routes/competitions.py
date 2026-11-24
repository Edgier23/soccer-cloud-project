from flask import Blueprint, render_template, current_app, abort, request, Response
from requests.exceptions import RequestException

from services.football_api import (
    get_leagues,
    get_standings,
    get_fixture_rounds,
    get_current_round,
    get_fixtures_by_round
)
from utils.competition_processing import (
    organize_catalog,
    build_browse_catalog,
    get_competition_category,
    get_country_flag
)
from utils.standings_processing import process_standings
from utils.charts import standings_points_chart
from utils.fixture_processing import process_fixture
from utils.knockout_processing import group_knockout_ties
from utils.competition_structure import (
    detect_tournaments,
    classify_rounds
)

competitions_bp = Blueprint("competitions", __name__)


@competitions_bp.route("/competitions")
def index():
    try:
        catalog = get_leagues()
    except (RequestException, ValueError) as error:
        current_app.logger.error(
            "Competition catalog error: %s", error
        )
        return "Unable to retrieve competitions.", 502

    featured = organize_catalog(catalog)
    browse = build_browse_catalog(catalog)

    browse["local_flag"] = get_country_flag(
        browse["local_competitions"]
    )

    browse["country_flags"] = {
        country: get_country_flag(competitions)
        for country, competitions in browse["countries"].items()
    }

    return render_template(
        "competitions.html",
        **featured,
        **browse
    )


@competitions_bp.route("/competitions/<int:league_id>")
def detail(league_id):

    # =====================================
    # COMPETITION INFORMATION
    # =====================================

    try:
        catalog = get_leagues()

    except (RequestException, ValueError) as error:
        current_app.logger.error(
            "Competition detail error: %s", error
        )
        return "Unable to retrieve competition.", 502

    competition = next(
        (
            item for item in catalog
            if item["league"]["id"] == league_id
        ),
        None
    )

    if competition is None:
        abort(404)

    # =====================================
    # SEASON SELECTION
    # =====================================

    all_seasons = competition.get("seasons", [])

    # Paid plan: show recent seasons, including the current one
    seasons = sorted(
        [
            season["year"]
            for season in all_seasons
            if season["year"] >= 2020
        ],
        reverse=True
    )

    # Default to the season API-Football marks as current
    current_season = next(
        (
            season["year"]
            for season in all_seasons
            if season.get("current") and season["year"] in seasons
        ),
        seasons[0] if seasons else None
    )

    selected_season = request.args.get("season", type=int)

    if selected_season not in seasons:
        selected_season = current_season

    # =====================================
    # ACTIVE TAB
    # =====================================

    active_tab = request.args.get("tab", "standings")

    if active_tab not in ("standings", "matches", "knockout"):
        active_tab = "standings"

    # =====================================
    # INITIAL DATA
    # =====================================

    standings = []
    rounds = []
    matches = []

    tournaments = []
    selected_tournament = None

    selected_round = None
    data_error = False

    has_knockout = False
    knockout_rounds = []

    selected_knockout_round = None
    knockout_ties = []

    if selected_season is not None:

        # =====================================
        # LOAD COMPETITION STRUCTURE
        # =====================================

        all_standings = []
        all_rounds = []

        standings_error = False
        rounds_error = False

        try:
            raw_standings = get_standings(
                league_id,
                selected_season
            )

            all_standings = process_standings(raw_standings)

        except (RequestException, ValueError):
            standings_error = True

            current_app.logger.exception(
                "Unable to retrieve standings for league %s",
                league_id
            )

        try:
            all_rounds = get_fixture_rounds(
                league_id,
                selected_season
            )

        except (RequestException, ValueError):
            rounds_error = True

            current_app.logger.exception(
                "Unable to retrieve rounds for league %s",
                league_id
            )

        # =====================================
        # DETECT INDEPENDENT TOURNAMENTS
        # =====================================

        if all_standings and all_rounds:

            tournaments = detect_tournaments(
                all_standings,
                all_rounds
            )

            if tournaments:

                tournaments.sort(
                    key=lambda tournament: all_rounds.index(
                        tournament["rounds"][0]
                    )
                )

                requested_tournament = request.args.get(
                    "tournament"
                )

                selected_tournament = next(
                    (
                        tournament
                        for tournament in tournaments
                        if tournament["name"] == requested_tournament
                    ),
                    tournaments[0]
                )

        # =====================================
        # FILTER BY SELECTED TOURNAMENT
        # =====================================

        if selected_tournament:

            available_standings = [
                selected_tournament["standings"]
            ]

            available_rounds = selected_tournament["rounds"]

        else:

            available_standings = all_standings
            available_rounds = all_rounds

        # =====================================
        # CLASSIFY AVAILABLE ROUNDS
        # =====================================

        round_structure = classify_rounds(available_rounds)

        regular_rounds = round_structure["matches"]
        knockout_rounds = round_structure["knockout"]

        has_knockout = round_structure["has_knockout"]

        # =====================================
        # STANDINGS TAB
        # =====================================

        if active_tab == "standings":

            standings = available_standings
            data_error = standings_error

        # =====================================
        # MATCHES TAB
        # =====================================

        elif active_tab == "matches":

            rounds = regular_rounds
            data_error = rounds_error

            requested_round = request.args.get("round")

            if requested_round in rounds:
                selected_round = requested_round

            elif rounds:
                try:
                    current_round = get_current_round(league_id, selected_season)
                except (RequestException, ValueError):
                    current_round = None

                selected_round = (
                    current_round if current_round in rounds else rounds[-1]
                )

            if selected_round:

                try:
                    raw_matches = get_fixtures_by_round(
                        league_id,
                        selected_season,
                        selected_round
                    )

                    matches = [
                        process_fixture(match)
                        for match in raw_matches
                    ]

                    matches.sort(
                        key=lambda match: match["date"] or ""
                    )

                except (RequestException, ValueError):
                    data_error = True

                    current_app.logger.exception(
                        "Unable to retrieve matches for league %s",
                        league_id
                    )

        elif active_tab == "knockout":

            data_error = rounds_error

            requested_round = request.args.get("round")

            if requested_round in knockout_rounds:
                selected_knockout_round = requested_round

            elif knockout_rounds:
                selected_knockout_round = knockout_rounds[-1]

            if selected_knockout_round:

                try:
                    raw_fixtures = get_fixtures_by_round(
                        league_id,
                        selected_season,
                        selected_knockout_round
                    )

                    fixtures = [
                        process_fixture(fixture)
                        for fixture in raw_fixtures
                    ]

                    knockout_ties = group_knockout_ties(
                        fixtures
                    )

                except (RequestException, ValueError):
                    data_error = True

                    current_app.logger.exception(
                        "Unable to retrieve knockout fixtures for league %s",
                        league_id
                    )

    # =====================================
    # PARTIAL KNOCKOUT RESPONSE
    # =====================================

    if (
        active_tab == "knockout"
        and request.args.get("partial") == "1"
    ):
        return render_template(
            "components/_knockout_ties.html",
            knockout_ties=knockout_ties,
            selected_knockout_round=selected_knockout_round,
            data_error=data_error
        )

    # =====================================
    # FULL PAGE RESPONSE
    # =====================================
    return render_template(
        "competition_detail.html",
        competition=competition,
        category=get_competition_category(competition),

        seasons=seasons,
        selected_season=selected_season,

        active_tab=active_tab,

        tournaments=tournaments,
        selected_tournament=selected_tournament,

        standings=standings,
        rounds=rounds,
        selected_round=selected_round,
        matches=matches,

        has_knockout=has_knockout,
        knockout_rounds=knockout_rounds,

        selected_knockout_round=selected_knockout_round,
        knockout_ties=knockout_ties,

        data_error=data_error
    )

@competitions_bp.route("/competitions/<int:league_id>/<int:season>/points.png")
def points_chart(league_id, season):
    """Matplotlib chart of points per team, served as a PNG image."""
    group_name = request.args.get("group")

    try:
        groups = process_standings(get_standings(league_id, season))

    except (RequestException, ValueError) as error:
        current_app.logger.error("Points chart error: %s", error)
        abort(502)

    # Pick the requested group (e.g. "Group A"), or the first table
    group = next(
        (item for item in groups if item["name"] == group_name),
        groups[0] if groups else None
    )

    if group is None:
        abort(404)

    png = standings_points_chart(group["teams"], group["name"])

    if png is None:
        abort(404)

    return Response(
        png,
        mimetype="image/png",
        headers={"Cache-Control": "public, max-age=300"}
    )
