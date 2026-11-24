"""Turn API-Football match statistics into rows for the match page."""

# (API name, label shown on the page), in display order
STAT_ORDER = [
    ("Ball Possession", "Possession"),
    ("Total Shots", "Total shots"),
    ("Shots on Goal", "Shots on target"),
    ("Corner Kicks", "Corners"),
    ("Fouls", "Fouls"),
    ("Offsides", "Offsides"),
    ("Yellow Cards", "Yellow cards"),
    ("Red Cards", "Red cards"),
    ("Passes %", "Pass accuracy"),
]


def to_number(value):
    """Convert values like 55, "55%" or None into a number."""
    if value is None:
        return 0
    if isinstance(value, str):
        try:
            return float(value.replace("%", "").strip())
        except ValueError:
            return 0
    return value


def team_stats(statistics, team_id):
    """Return {stat type: value} for one team."""
    for team in statistics:
        if team["team"]["id"] == team_id:
            return {s["type"]: s["value"] for s in team["statistics"]}
    return {}


def process_match_stats(statistics, home_id, away_id):
    """Build side-by-side stat rows with the home team's share of each stat."""
    home = team_stats(statistics, home_id)
    away = team_stats(statistics, away_id)

    rows = []

    for api_name, label in STAT_ORDER:
        if api_name not in home and api_name not in away:
            continue

        home_value = home.get(api_name)
        away_value = away.get(api_name)

        home_number = to_number(home_value)
        away_number = to_number(away_value)
        total = home_number + away_number

        rows.append({
            "label": label,
            "home": home_value if home_value is not None else 0,
            "away": away_value if away_value is not None else 0,
            "home_share": round(home_number / total * 100) if total else 50,
        })

    return rows
