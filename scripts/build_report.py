"""Generate a lightweight report about the deck."""

from collections import Counter

from auroradeck.core import DeckBuilder


def build_report(count: int = 5) -> Counter:
    deck = DeckBuilder().generate_deck(count=count)
    moods = [card["mood"] for card in deck]
    return Counter(moods)


if __name__ == "__main__":
    print(build_report())
