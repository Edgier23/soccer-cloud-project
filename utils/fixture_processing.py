def process_fixture(match):
    """Normalize an API-Football fixture response."""

    fixture = match.get("fixture") or {}
    league = match.get("league") or {}
    teams = match.get("teams") or {}
    goals = match.get("goals") or {}
    score = match.get("score") or {}

    home = teams.get("home") or {}
    away = teams.get("away") or {}

    return {
        "fixture_id": fixture.get("id"),
        "date": fixture.get("date"),
        "status": (fixture.get("status") or {}).get("short"),
        "round": league.get("round"),

        "home": {
            "id": home.get("id"),
            "name": home.get("name"),
            "logo": home.get("logo"),
            "winner": home.get("winner"),
            "goals": goals.get("home"),
        },

        "away": {
            "id": away.get("id"),
            "name": away.get("name"),
            "logo": away.get("logo"),
            "winner": away.get("winner"),
            "goals": goals.get("away"),
        },

        "score": {
            "fulltime": score.get("fulltime"),
            "extratime": score.get("extratime"),
            "penalties": score.get("penalty"),
        },
    }