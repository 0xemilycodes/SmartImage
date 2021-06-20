"""Helpers to format AuroraDeck cards into strings."""

from typing import Dict


def human_card(card: Dict) -> str:
    mood = card.get("mood", "steady")
    title = card.get("title", "untitled")
    note = card.get("payload", {}).get("note", "no note")
    stamp = card.get("stamp", card.get("timestamp", ""))
    return f"[{stamp}] {title} ({mood}) — {note}"


def assemble(deck: Dict) -> str:
    return "\n".join([human_card(card) for card in deck])
