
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
    app.config["CACHE_TYPE"] = "FileSystemCache"
    # App Engine only allows writing to /tmp
    if os.getenv("GAE_ENV", "").startswith("standard"):
        app.config["CACHE_DIR"] = "/tmp/cache"
    else:
        app.config["CACHE_DIR"] = "instance/cache"
    app.config["CACHE_DEFAULT_TIMEOUT"] = 900
    app.config["CACHE_THRESHOLD"] = 1000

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


@cache.memoize(timeout=86400)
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

@cache.memoize(timeout=86400)
def get_fixture_rounds(league_id, season):
    """Retrieve competition rounds for a given season."""

    if not API_KEY:
        raise ValueError("API_FOOTBALL_KEY is not configured")

    print("CACHE MISS: Fetching competition rounds...")

    response = requests.get(
        f"{API_URL}/fixtures/rounds",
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
        raise ValueError(
            f"API-Football error: {data['errors']}"
        )

    return data.get("response", [])

@cache.memoize(timeout=3600)
def get_fixtures_by_round(league_id, season, round_name):
    """Retrieve fixtures for a competition round."""

    if not API_KEY:
        raise ValueError("API_FOOTBALL_KEY is not configured")

    print("CACHE MISS: Fetching fixtures by round...")

    response = requests.get(
        f"{API_URL}/fixtures",
        headers={"x-apisports-key": API_KEY},
        params={
            "league": league_id,
            "season": season,
            "round": round_name
        },
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    if data.get("errors"):
        raise ValueError(
            f"API-Football error: {data['errors']}"
        )

    return data.get("response", [])
@cache.memoize(timeout=30)
def get_live_fixtures():
    """Retrieve all matches currently in play."""

    if not API_KEY:
        raise ValueError("API_FOOTBALL_KEY is not configured")

    print("CACHE MISS: Fetching live matches...")

    response = requests.get(
        f"{API_URL}/fixtures",
        headers={"x-apisports-key": API_KEY},
        params={"live": "all"},
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    if data.get("errors"):
        raise ValueError(f"API-Football error: {data['errors']}")

    return data.get("response", [])


@cache.memoize(timeout=60)
def get_fixture(fixture_id):
    """Retrieve one match, including events and statistics."""

    if not API_KEY:
        raise ValueError("API_FOOTBALL_KEY is not configured")

    print("CACHE MISS: Fetching match details...")

    response = requests.get(
        f"{API_URL}/fixtures",
        headers={"x-apisports-key": API_KEY},
        params={"id": fixture_id},
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    if data.get("errors"):
        raise ValueError(f"API-Football error: {data['errors']}")

    results = data.get("response", [])
    return results[0] if results else None


@cache.memoize(timeout=3600)
def get_current_round(league_id, season):
    """Return the round currently being played, or None."""

    if not API_KEY:
        raise ValueError("API_FOOTBALL_KEY is not configured")

    response = requests.get(
        f"{API_URL}/fixtures/rounds",
        headers={"x-apisports-key": API_KEY},
        params={"league": league_id, "season": season, "current": "true"},
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    if data.get("errors"):
        raise ValueError(f"API-Football error: {data['errors']}")

    results = data.get("response", [])
    return results[0] if results else None