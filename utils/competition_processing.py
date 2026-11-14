
from config.constants import (
    TOP_LEAGUES,
    CONTINENTAL_COMPETITIONS
)

from config.competition_config import (
    DEFAULT_COUNTRY,
    FEATURED_COUNTRIES,
    CONTINENTAL_GROUPS,
    REGION_ORDER,
)

def get_competitions_by_ids(catalog, ids):
    """Return selected competitions in the configured order."""

    competitions_by_id = {
        item["league"]["id"]: item
        for item in catalog
    }

    return [
        competitions_by_id[league_id]
        for league_id in ids
        if league_id in competitions_by_id
    ]


def organize_catalog(catalog):
    """Prepare featured competitions for the frontend."""

    return {
        "featured_leagues": get_competitions_by_ids(
            catalog, TOP_LEAGUES
        ),
        "continental_competitions": get_competitions_by_ids(
            catalog, CONTINENTAL_COMPETITIONS
        )
    }


def sort_competitions(competitions):
    """Sort competitions by name and ID."""
    return sorted(
        competitions,
        key=lambda item: (
            item["league"]["name"].casefold(),
            item["league"]["id"]
        )
    )


def build_browse_catalog(catalog, user_country=None):
    """Organize competitions for the browse section."""

    selected_country = user_country or DEFAULT_COUNTRY

    # Index the catalog without losing competition metadata
    competitions_by_id = {
        item["league"]["id"]: item
        for item in catalog
    }

    assigned_ids = set()

    # 1. User country
    local_competitions = []

    # 2. Continental competitions
    continental = {}

    # 3. World competitions
    world_competitions = []

    # 4. National competitions
    countries = {}

    # First, identify continental competitions
    for region in REGION_ORDER:
        continental[region] = []

        for league_id in CONTINENTAL_GROUPS.get(region, []):
            item = competitions_by_id.get(league_id)

            if item is not None and league_id not in assigned_ids:
                continental[region].append(item)
                assigned_ids.add(league_id)

        continental[region] = sort_competitions(
            continental[region]
        )

    # Organize remaining competitions
    for item in catalog:
        league_id = item["league"]["id"]

        if league_id in assigned_ids:
            continue

        country_name = (
            item.get("country") or {}
        ).get("name") or "Unknown"

        if country_name == "World":
            world_competitions.append(item)

        elif country_name == selected_country:
            local_competitions.append(item)

        else:
            countries.setdefault(country_name, []).append(item)

        assigned_ids.add(league_id)

    # Sort countries by our display preferences
    prioritized_countries = [
        country
        for country in FEATURED_COUNTRIES
        if country in countries
    ]

    remaining_countries = sorted(
        (
            country
            for country in countries
            if country not in prioritized_countries
        ),
        key=str.casefold
    )

    ordered_countries = {
        country: sort_competitions(countries[country])
        for country in (
            prioritized_countries + remaining_countries
        )
    }

    return {
        "user_country": selected_country,
        "local_competitions": sort_competitions(
            local_competitions
        ),
        "world_competitions": sort_competitions(
            world_competitions
        ),
        "continental_regions": continental,
        "countries": ordered_countries,
    }

def get_country_flag(competitions):
    """Return the flag URL from a country's competitions."""
    for item in competitions:
        flag = (item.get("country") or {}).get("flag")
        if flag:
            return flag

    return None

def get_competition_category(competition):
    """Return the competition's display category."""

    league_id = competition["league"]["id"]

    # Check continental competitions first
    for region, league_ids in CONTINENTAL_GROUPS.items():
        if league_id in league_ids:
            return region

    # National competitions and international tournaments
    return competition["country"]["name"]
