import json
import os

DEFAULT_STATS_FILE = "stats.json"

DEFAULT_STATS = {
    "hands_played": 0,
    "wins": 0,
    "losses": 0,
    "pushes": 0,
    "blackjacks": 0,
    "bankroll": 500.0,
}


def load_stats(filepath=DEFAULT_STATS_FILE):
    """Load player statistics from JSON, returning defaults if missing or invalid."""
    if not os.path.exists(filepath):
        return DEFAULT_STATS.copy()

    try:
        with open(filepath, "r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, dict):
            return DEFAULT_STATS.copy()

        stats = DEFAULT_STATS.copy()
        for key in DEFAULT_STATS:
            if key in data:
                stats[key] = data[key]
        stats["bankroll"] = round(float(stats["bankroll"]), 2)
        return stats
    except (json.JSONDecodeError, OSError, ValueError, TypeError):
        return DEFAULT_STATS.copy()


def save_stats(stats, filepath=DEFAULT_STATS_FILE):
    """Persist player statistics to a local JSON file."""
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(stats, file, indent=4)


def record_round(stats, outcome, bankroll, is_blackjack=False):
    """Update cumulative statistics after a completed round."""
    stats["hands_played"] += 1
    if outcome == "win":
        stats["wins"] += 1
        if is_blackjack:
            stats["blackjacks"] += 1
    elif outcome == "loss":
        stats["losses"] += 1
    elif outcome == "push":
        stats["pushes"] += 1
    stats["bankroll"] = round(float(bankroll), 2)
    return stats


def format_stats_summary(stats):
    """Return a readable multi-line career statistics summary."""
    hands = stats["hands_played"]
    win_rate = (stats["wins"] / hands * 100) if hands > 0 else 0.0
    lines = [
        "\n=== Career Session Statistics ===",
        f"Hands Played:       {hands}",
        f"Wins:               {stats['wins']} (Natural Blackjacks: {stats['blackjacks']})",
        f"Losses:             {stats['losses']}",
        f"Pushes (Ties):      {stats['pushes']}",
        f"Win Rate:           {win_rate:.1f}%",
        f"Current Bankroll:   ${stats['bankroll']:.2f}",
        "=================================",
    ]
    return "\n".join(lines)