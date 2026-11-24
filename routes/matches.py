from flask import Blueprint, render_template, request, current_app
from requests.exceptions import RequestException

from services.football_api import get_fixtures, get_live_fixtures
from utils.match_processing import group_matches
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