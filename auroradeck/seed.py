"""Seed helpers for generating AuroraDeck cards."""

from datetime import datetime
from random import choice, randint

CARD_TEMPLATES = [
    "Project log",
    "Metrics snapshot",
    "Experiment note",
    "Deployment diary"
]


def seed_card(title=None, mood=None):
    title = title or choice(CARD_TEMPLATES)
    mood = mood or choice(["curious", "optimistic", "cautious", "ready"])
    return {
        "title": title,
        "mood": mood,
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "payload": {
            "score": randint(40, 95),
            "note": f"Tracked by AuroraDeck at {datetime.utcnow().strftime('%H:%M')}"
        }
    }
