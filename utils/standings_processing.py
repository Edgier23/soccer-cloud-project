def process_standings(api_response):
    """
    Normalize API-Football standings into
    a list of groups and their teams.
    """

    if not api_response:
        return []

    league = api_response[0].get("league", {})
    raw_groups = league.get("standings", [])

    processed_groups = []

    for group in raw_groups:
        if not group:
            continue

        teams = []

        for entry in group:
            record = entry.get("all") or {}
            goals = record.get("goals") or {}

            teams.append({
                "rank": entry.get("rank"),
                "team_id": entry.get("team", {}).get("id"),
                "team_name": entry.get("team", {}).get("name"),
                "team_logo": entry.get("team", {}).get("logo"),
                "played": record.get("played"),
                "wins": record.get("win"),
                "draws": record.get("draw"),
                "losses": record.get("lose"),
                "goals_for": goals.get("for"),
                "goals_against": goals.get("against"),
                "goal_difference": entry.get("goalsDiff"),
                "points": entry.get("points"),
                "form": entry.get("form"),
                "description": entry.get("description"),
            })

        processed_groups.append({
            "name": group[0].get("group", "Standings"),
            "teams": teams,
        })

    return processed_groups
