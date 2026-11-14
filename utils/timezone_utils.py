from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def get_user_date(user_timezone=None):
    """Return today's date using the user's timezone."""

    user_timezone = user_timezone or "UTC"

    try:
        timezone = ZoneInfo(user_timezone)
    except (ZoneInfoNotFoundError, ValueError):
        user_timezone = "UTC"
        timezone = ZoneInfo("UTC")

    now = datetime.now(timezone)

    # Format required by API-Football
    today = now.strftime("%Y-%m-%d")

    # Format displayed in the frontend
    display_date = f"{now:%B} {now.day}, {now.year}"

    return today, display_date, user_timezone
