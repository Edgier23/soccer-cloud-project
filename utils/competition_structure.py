import re
import unicodedata
from collections import defaultdict


def normalize_label(value):
    """
    Normalize a label for comparison without
    modifying its original display value.
    """

    text = unicodedata.normalize(
        "NFKD", str(value or "")
    )

    text = "".join(
        char for char in text
        if not unicodedata.combining(char)
    )

    return " ".join(text.casefold().split())


def extract_tournament_name(group_name):
    """
    Extract a possible tournament name from
    a standings group label.
    """

    if ":" not in group_name:
        return None

    return group_name.rsplit(":", 1)[-1].strip()


def extract_round_prefix(round_name):
    """
    Extract the prefix of a round such as:
    'Apertura - 1' -> 'Apertura'
    'Clausura - Final' -> 'Clausura'
    """

    match = re.match(
        r"^(.+?)\s+-\s+(.+)$",
        round_name
    )

    if not match:
        return None

    return match.group(1).strip()


def detect_tournaments(standings, rounds):
    """
    Detect independent tournaments by matching
    standings labels with round prefixes.

    Returns an empty list when independent
    tournaments cannot be established.
    """

    round_groups = defaultdict(list)

    for round_name in rounds:

        prefix = extract_round_prefix(round_name)

        if prefix:
            key = normalize_label(prefix)
            round_groups[key].append(round_name)

    candidates = []

    for group in standings:

        group_name = group.get("name", "")

        tournament_name = extract_tournament_name(
            group_name
        )

        if not tournament_name:
            continue

        key = normalize_label(tournament_name)

        if key not in round_groups:
            continue

        candidates.append({
            "name": tournament_name,
            "standings": group,
            "rounds": round_groups[key]
        })

    # Multiple matching subdivisions are required.
    # A single matching label is not sufficient evidence
    # of independent tournaments.

    if len(candidates) < 2:
        return []

    names = {
        normalize_label(item["name"])
        for item in candidates
    }

    if len(names) != len(candidates):
        return []

    return candidates

# =========================================
# ROUND CLASSIFICATION
# =========================================

KNOCKOUT_STAGES = {
    "round of 32",
    "round of 16",
    "round of 8",
    "quarter-finals",
    "quarterfinals",
    "semi-finals",
    "semifinals",
    "final",
    "3rd place final",
    "third place",
    "knockout round play-offs",
    "reclasificacion",
    "reclassification",
    "repechaje",
}


def get_round_stage(round_name):
    """
    Extract the stage name from a round.

    Examples:
        'Apertura - Final' -> 'final'
        'Clausura - 1' -> '1'
        'Quarter-finals' -> 'quarter-finals'
    """

    stage = round_name.rsplit(" - ", 1)[-1]

    return normalize_label(stage)


def classify_rounds(rounds):
    """
    Separate regular matches from knockout rounds.

    Unknown round formats remain in Matches
    until their structure can be verified.
    """

    regular_rounds = []
    knockout_rounds = []

    for round_name in rounds:

        stage = get_round_stage(round_name)

        is_knockout = (
            stage in KNOCKOUT_STAGES
            or stage.endswith(" - final")
        )

        # Some domestic competitions use Play-offs
        # as a knockout stage within a named tournament.
        # A standalone 'Play-offs' is ambiguous and
        # must not be classified automatically.

        if stage == "play-offs":
            is_knockout = " - " in round_name

        if is_knockout:
            knockout_rounds.append(round_name)
        else:
            regular_rounds.append(round_name)

    return {
        "matches": regular_rounds,
        "knockout": knockout_rounds,
        "has_knockout": bool(knockout_rounds)
    }