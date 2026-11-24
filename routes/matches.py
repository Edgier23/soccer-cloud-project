from flask import Blueprint, render_template, request, current_app, abort, Response
from requests.exceptions import RequestException

from services.football_api import get_fixtures, get_live_fixtures, get_fixture
from utils.match_processing import group_matches
from utils.stats_processing import process_match_stats
from utils.charts import match_stats_chart
from utils.timezone_utils import get_user_date

matches_bp = Blueprint("matches", __name__)


@matches_bp.route("/")
def home():
    today, display_date, user_timezone = get_user_date(
        request.args.get("timezone")
    )

    try:
        fixtures = get_fixtures(today, user_timezone)

    except (RequestException, ValueError) as error:
        current_app.logger.error("Fixtures error: %s", error)
        return "Unable to retrieve matches.", 502

    leagues = group_matches(fixtures)

    return render_template(
        "index.html",
        leagues=leagues,
        selected_date=display_date,
        user_timezone=user_timezone
    )


@matches_bp.route("/live")
def live():
    try:
        fixtures = get_live_fixtures()

    except (RequestException, ValueError) as error:
        current_app.logger.error("Live fixtures error: %s", error)
        return "Unable to retrieve live matches.", 502

    leagues = group_matches(fixtures)

    return render_template(
        "index.html",
        leagues=leagues,
        page_title="Live Matches",
        selected_date="Refreshes every 60 seconds",
        empty_message="No matches are being played right now.",
        is_live=True
    )

@matches_bp.route("/match/<int:fixture_id>")
def detail(fixture_id):
    try:
        match = get_fixture(fixture_id)

    except (RequestException, ValueError) as error:
        current_app.logger.error("Match detail error: %s", error)
        return "Unable to retrieve match.", 502

    if match is None:
        abort(404)

    stats = process_match_stats(
        match.get("statistics") or [],
        match["teams"]["home"]["id"],
        match["teams"]["away"]["id"]
    )

    return render_template(
        "match_detail.html",
        match=match,
        stats=stats
    )

@matches_bp.route("/match/<int:fixture_id>/chart.png")
def detail_chart(fixture_id):
    """Matplotlib chart of the match statistics, served as a PNG image."""
    try:
        match = get_fixture(fixture_id)

    except (RequestException, ValueError) as error:
        current_app.logger.error("Match chart error: %s", error)
        abort(502)

    if match is None:
        abort(404)

    stats = process_match_stats(
        match.get("statistics") or [],
        match["teams"]["home"]["id"],
        match["teams"]["away"]["id"]
    )

    png = match_stats_chart(
        stats,
        match["teams"]["home"]["name"],
        match["teams"]["away"]["name"]
    )

    if png is None:
        abort(404)

    return Response(
        png,
        mimetype="image/png",
        headers={"Cache-Control": "public, max-age=60"}
    )