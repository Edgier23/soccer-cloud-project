"""Server-side charts rendered with Matplotlib."""

import io
import os

# App Engine only allows writing to /tmp, so Matplotlib's font cache goes there
if os.getenv("GAE_ENV", "").startswith("standard"):
    os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib")

import matplotlib

matplotlib.use("Agg")  # draw without a screen (servers have no display)

import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

from utils.stats_processing import to_number

HOME_COLOR = "#F15A22"   # UTSA orange, matches the site
AWAY_COLOR = "#7A9CD6"
TEXT_COLOR = "#111827"
MUTED_COLOR = "#4B5563"
GRID_COLOR = "#D1D5DB"

# Count stats share one scale (percentages stay in the bars above the chart)
COUNT_STATS = [
    "Total shots",
    "Shots on target",
    "Corners",
    "Fouls",
    "Offsides",
    "Yellow cards",
    "Red cards",
]


def match_stats_chart(stats, home_name, away_name):
    """Return a PNG (bytes) comparing both teams' match statistics."""

    rows = [row for row in stats if row["label"] in COUNT_STATS]

    if not rows:
        return None

    rows = rows[::-1]  # so the first stat is drawn at the top
    labels = [row["label"] for row in rows]
    home = [to_number(row["home"]) for row in rows]
    away = [to_number(row["away"]) for row in rows]

    positions = range(len(rows))
    bar_height = 0.38

    fig, ax = plt.subplots(figsize=(7, 0.6 * len(rows) + 1.2), dpi=120)

    ax.barh([p + bar_height / 2 for p in positions], home,
            height=bar_height, color=HOME_COLOR, label=home_name)
    ax.barh([p - bar_height / 2 for p in positions], away,
            height=bar_height, color=AWAY_COLOR, label=away_name)

    # Value labels at the end of each bar
    largest = max(home + away) or 1
    for p, home_value, away_value in zip(positions, home, away):
        ax.text(home_value + largest * 0.01, p + bar_height / 2,
                f"{home_value:g}", va="center", color=TEXT_COLOR, fontsize=8)
        ax.text(away_value + largest * 0.01, p - bar_height / 2,
                f"{away_value:g}", va="center", color=TEXT_COLOR, fontsize=8)

    # Styling for the dark site theme
    ax.set_xlim(0, largest * 1.12)
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.set_yticks(list(positions))
    ax.set_yticklabels(labels, color=TEXT_COLOR, fontsize=9)
    ax.tick_params(axis="x", colors=MUTED_COLOR, labelsize=8)
    ax.tick_params(axis="y", length=0)

    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.grid(axis="x", color=GRID_COLOR, linewidth=0.6)
    ax.set_axisbelow(True)

    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2,
              frameon=False, labelcolor=TEXT_COLOR, fontsize=9)

    # Save to memory instead of a file
    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", facecolor="white", bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)

    return buffer.getvalue()

def standings_points_chart(teams, title):
    """Return a PNG (bytes) of points for each team in a standings table."""

    if not teams:
        return None

    teams = teams[::-1]  # so the leader is drawn at the top
    names = [f"{team['rank']}. {team['team_name']}" for team in teams]
    points = [team["points"] or 0 for team in teams]
    positions = range(len(teams))

    fig, ax = plt.subplots(figsize=(7, 0.32 * len(teams) + 1.2), dpi=120)

    ax.barh(list(positions), points, height=0.7, color=HOME_COLOR)

    # Points label at the end of each bar
    largest = max(points) or 1
    for p, value in zip(positions, points):
        ax.text(value + largest * 0.01, p, str(value),
                va="center", color=TEXT_COLOR, fontsize=8)

    ax.set_title(title, loc="left", color=TEXT_COLOR, fontsize=11)
    ax.set_xlabel("Points", color=MUTED_COLOR, fontsize=9)
    ax.set_xlim(0, largest * 1.1)
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.set_yticks(list(positions))
    ax.set_yticklabels(names, color=TEXT_COLOR, fontsize=8)
    ax.set_ylim(-0.6, len(teams) - 0.4)
    ax.tick_params(axis="x", colors=MUTED_COLOR, labelsize=8)
    ax.tick_params(axis="y", length=0)

    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.grid(axis="x", color=GRID_COLOR, linewidth=0.6)
    ax.set_axisbelow(True)

    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", facecolor="white", bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)

    return buffer.getvalue()