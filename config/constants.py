# Preferred competitions
TOP_LEAGUES = [
    39, 78, 140, 135, 61,
    71, 144, 94, 128, 262
]

LEAGUE_NAMES = {
    39: "Premier League",
    78: "Bundesliga",
    140: "LaLiga",
    135: "Serie A",
    61: "Ligue 1",
    71: "Brasileirão Série A",
    144: "Belgian Pro League",
    94: "Liga Portugal",
    128: "Liga Profesional Argentina",
    262: "Liga MX"
}

LEAGUE_PRIORITY = {
    league_id: rank
    for rank, league_id in enumerate(TOP_LEAGUES)
}

# Featured continental club competitions
CONTINENTAL_COMPETITIONS = [
    2,    # UEFA Champions League
    3,    # UEFA Europa League
    848,  # UEFA Europa Conference League
    13,   # CONMEBOL Libertadores
    11,   # CONMEBOL Sudamericana
    16,   # CONCACAF Champions League
    17,   # AFC Champions League Elite
    12,   # CAF Champions League
    27,   # OFC Champions League
]
