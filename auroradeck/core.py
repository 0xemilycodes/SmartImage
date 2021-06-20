"""Deck builder abstractions for AuroraDeck."""

from dataclasses import dataclass
from datetime import datetime, timedelta
from random import choice, randint
from typing import Dict, List, Optional

from .seed import seed_card


@dataclass
class DeckBuilder:
    owner: str = "solo maintainer"
    moods: List[str] = None
    context_line: str = "nightly sketch"

    def __post_init__(self):
        if self.moods is None:
            self.moods = ["wired", "steady", "leaning in"]

    def generate_deck(self, count: int = 3, anchor: Optional[datetime] = None) -> List[Dict]:
        """Return a list of deck cards with context-specific tweaks."""

        anchor = anchor or datetime.utcnow()
        cards = []
        for index in range(count):
            card = seed_card()
            card["title"] = f"{self.context_line} · {card['title']}"
            card["mood"] = choice(self.moods)
            card["stamp"] = (anchor - timedelta(minutes=randint(10, 420))).isoformat() + "Z"
            card["payload"]["slot"] = index + 1
            cards.append(card)
        return cards
