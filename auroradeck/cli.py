"""CLI entry point for refreshing the AuroraDeck log."""

from argparse import ArgumentParser
from datetime import datetime
from typing import Optional

from .core import DeckBuilder
from .formatters import assemble


def parse_args() -> Optional[int]:
    parser = ArgumentParser(description="Refresh the AuroraDeck deck")
    parser.add_argument("--cards", type=int, default=4, help="Number of cards to generate")
    args = parser.parse_args()
    return args.cards


def main():
    cards = parse_args()
    builder = DeckBuilder(context_line="evening log")
    deck = builder.generate_deck(count=cards, anchor=datetime.utcnow())
    print(assemble(deck))
