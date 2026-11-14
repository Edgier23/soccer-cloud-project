
import os
import requests
from dotenv import load_dotenv
from flask_caching import Cache

load_dotenv()

cache = Cache()

API_URL = "https://v3.football.api-sports.io"
API_KEY = os.getenv("API_FOOTBALL_KEY")


def init_cache(app):
    """Initialize the cache with the Flask application."""
    app.config["CACHE_TYPE"] = "SimpleCache"
    app.config["CACHE_DEFAULT_TIMEOUT"] = 900
    cache.init_app(app)


@cache.memoize(timeout=3600)
def get_fixtures(date, timezone="UTC"):
    """Retrieve football fixtures for a specific date."""

    if not API_KEY:
        raise ValueError("API_FOOTBALL_KEY is missing")

    print("CACHE MISS: Fetching data from API-Football...")

    response = requests.get(
        f"{API_URL}/fixtures",
        headers={"x-apisports-key": API_KEY},
        params={
            "date": date,
            "timezone": timezone
        },
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    if data.get("errors"):
        raise ValueError(f"API-Football error: {data['errors']}")

    return data.get("response", [])


@cache.memoize(timeout=3600)
def get_standings(league_id, season):
    """Retrieve league standings for a given season."""

    if not API_KEY:
        raise ValueError("API_FOOTBALL_KEY is missing")

    print("CACHE MISS: Fetching league standings...")

    response = requests.get(
        f"{API_URL}/standings",
        headers={"x-apisports-key": API_KEY},
        params={
            "league": league_id,
            "season": season
        },
        timeout=15
    )

    response.raise_for_status()
    data = response.json()

    if data.get("errors"):
        raise ValueError(f"API-Football error: {data['errors']}")

    return data.get("response", [])


@cache.memoize(timeout=3600)
def get_leagues(league_id=None):
    """Retrieve available leagues and cups from API-Football."""

    if not API_KEY:
        raise ValueError("API_FOOTBALL_KEY is not configured")

    params = {}

    if league_id is not None:
        params["id"] = league_id

    print("CACHE MISS: Fetching competition catalog...")

    response = requests.get(
        f"{API_URL}/leagues",
        headers={"x-apisports-key": API_KEY},
        params=params,
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    if data.get("errors"):
        raise ValueError(
            f"API-Football error: {data['errors']}"
        )

    return data.get("response", [])
