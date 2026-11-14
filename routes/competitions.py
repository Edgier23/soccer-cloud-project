
from flask import Blueprint, render_template, current_app, abort, request
from requests.exceptions import RequestException

from services.football_api import (
    get_leagues,
    get_standings
)
from utils.competition_processing import (
    organize_catalog,
    build_browse_catalog,
    get_competition_category,
    get_country_flag
)
from utils.standings_processing import process_standings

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

    # Seasons accessible through our current Free plan
    seasons = sorted(
        [
            season["year"]
            for season in competition.get("seasons", [])
            if season["year"] in (2022, 2023, 2024)
        ],
        reverse=True
    )

    selected_season = request.args.get(
        "season", type=int
    )

    if selected_season not in seasons:
        selected_season = seasons[0] if seasons else None

    standings = []

    if selected_season is not None:
        try:
            raw_standings = get_standings(
                league_id,
                selected_season
            )

            standings = process_standings(raw_standings)

        except Exception:
            current_app.logger.exception(
                "Unable to retrieve standings for league %s",
                league_id
            )

    return render_template(
        "competition_detail.html",
        competition=competition,
        category=get_competition_category(competition),
        seasons=seasons,
        standings=standings,
        selected_season=selected_season
    )
