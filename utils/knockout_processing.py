from collections import defaultdict

FINISHED_STATUSES = {"FT", "AET", "PEN"}


def process_tie(matches):
    """
    Evaluate a single knockout tie.

    Assumes matches belong to the same encounter.
    Does not determine competition champions.
    """

    if not matches:
        return None

    team_ids = {
        team["id"]
        for match in matches
        for team in (match["home"], match["away"])
    }

    if len(team_ids) != 2 or None in team_ids:
        return {
            "winner": None,
            "reason": "Invalid team pairing"
        }

    if any(
        match["status"] not in FINISHED_STATUSES
        for match in matches
    ):
        return {
            "winner": None,
            "reason": "Incomplete matches"
        }

    if len(matches) == 1:
        match = matches[0]

        for side in ("home", "away"):
            if match[side]["winner"] is True:
                return {
                    "winner": match[side]["name"],
                    "winner_id": match[side]["id"],
                    "reason": "Confirmed match winner",
                    "penalties": (
                        {
                            match["home"]["id"]: match["score"]["penalties"]["home"],
                            match["away"]["id"]: match["score"]["penalties"]["away"]
                        }
                        if (
                            match["score"].get("penalties")
                            and match["score"]["penalties"].get("home") is not None
                            and match["score"]["penalties"].get("away") is not None
                        )
                        else None
                    )
                }

        return {
            "winner": None,
            "reason": "Winner unavailable"
        }

    if len(matches) != 2:
        return {
            "winner": None,
            "reason": "Unsupported tie structure"
        }

    totals = {team_id: 0 for team_id in team_ids}
    names = {}

    for match in matches:
        home = match["home"]
        away = match["away"]

        if home["goals"] is None or away["goals"] is None:
            return {
                "winner": None,
                "reason": "Missing scores"
            }

        totals[home["id"]] += home["goals"]
        totals[away["id"]] += away["goals"]

        names[home["id"]] = home["name"]
        names[away["id"]] = away["name"]

    first_id, second_id = totals.keys()

    if totals[first_id] == totals[second_id]:

        # Check whether the second leg was
        # decided by a penalty shootout.

        last_match = sorted(
            matches,
            key=lambda match: match["date"] or ""
        )[-1]

        penalties = last_match["score"].get("penalties")

        if (
            penalties
            and penalties.get("home") is not None
            and penalties.get("away") is not None
        ):

            home_penalties = penalties["home"]
            away_penalties = penalties["away"]

            if home_penalties != away_penalties:

                winner = (
                    last_match["home"]
                    if home_penalties > away_penalties
                    else last_match["away"]
                )

                return {
                    "winner": winner["name"],
                    "winner_id": winner["id"],
                    "aggregate": totals,
                    "penalties": {
                        last_match["home"]["id"]: home_penalties,
                        last_match["away"]["id"]: away_penalties
                    },
                    "reason": "Penalty shootout"
                }

        return {
            "winner": None,
            "aggregate": totals,
            "reason": "Aggregate draw — tiebreaker required"
        }

    winner_id = max(totals, key=totals.get)

    return {
        "winner": names[winner_id],
        "winner_id": winner_id,
        "aggregate": totals,
        "reason": "Aggregate score"
    }

def group_knockout_ties(fixtures):
    """
    Group knockout fixtures by team pairing.

    Fixtures must belong to the same competition,
    season, and round.
    """

    grouped = defaultdict(list)

    for match in fixtures:

        home_id = match["home"]["id"]
        away_id = match["away"]["id"]

        if (
            home_id is None
            or away_id is None
            or home_id == away_id
        ):
            continue

        pairing = frozenset({
            home_id,
            away_id
        })

        grouped[pairing].append(match)

    ties = []

    for matches in grouped.values():

        matches.sort(
            key=lambda match: match["date"] or ""
        )

        result = process_tie(matches)

        ties.append({
            "matches": matches,
            "result": result
        })

    return ties