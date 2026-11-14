
# Default country until we implement user country preferences
DEFAULT_COUNTRY = "USA"

# Countries displayed before the alphabetical catalog
FEATURED_COUNTRIES = [
    "England",
    "Germany",
    "Spain",
    "Italy",
    "France",
]

# Continental competition IDs grouped by region
CONTINENTAL_GROUPS = {
    "Europe": [
        2,    # UEFA Champions League
        3,    # UEFA Europa League
        848,  # UEFA Europa Conference League
        4,    # Euro Championship
        5,    # UEFA Nations League
        531,  # UEFA Super Cup
    ],
    "North America": [
        16,   # CONCACAF Champions League
        22,   # CONCACAF Gold Cup
        536,  # CONCACAF Nations League
        1028, # CONCACAF Central American Cup
    ],
    "South America": [
        13,   # CONMEBOL Libertadores
        11,   # CONMEBOL Sudamericana
        541,  # CONMEBOL Recopa
    ],
    "Asia": [
        17,   # AFC Champions League Elite
        18,   # AFC Champions League Two
        7,    # Asian Cup
    ],
    "Africa": [
        12,   # CAF Champions League
        20,   # CAF Confederation Cup
        6,    # Africa Cup of Nations
    ],
    "Oceania": [
        27,   # OFC Champions League
        806,  # OFC Nations Cup
    ],
}

REGION_ORDER = [
    "Europe",
    "North America",
    "South America",
    "Asia",
    "Africa",
    "Oceania",
]
