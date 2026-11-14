from config.constants import LEAGUE_PRIORITY


def group_matches(fixtures):
    """Group fixtures by league and sort them."""

    grouped = {}

    for match in fixtures:
        league = match["league"]
        league_id = league["id"]

        if league_id not in grouped:
            grouped[league_id] = {
                "id": league_id,
                "name": league["name"],
                "country": league["country"],
                "logo": league["logo"],
                "flag": league.get("flag"),
                "matches": []
            }

        grouped[league_id]["matches"].append(match)

    for league in grouped.values():
        league["matches"].sort(
            key=lambda match: match["fixture"]["timestamp"]
        )

    return sorted(
        grouped.values(),
        key=lambda league: (
            LEAGUE_PRIORITY.get(league["id"], 999),
            league["country"],
            league["name"]
        )
    )
