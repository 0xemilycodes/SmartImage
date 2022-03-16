import pytest

from auroradeck.core import DeckBuilder


def test_deck_builder_length():
    builder = DeckBuilder()
    deck = builder.generate_deck(count=2)
    assert isinstance(deck, list)
    assert len(deck) == 2


@pytest.mark.parametrize("mood", ["wired", "steady"])
def test_deck_builder_mood_switch(mood):
    builder = DeckBuilder(moods=[mood])
    deck = builder.generate_deck(count=1)
    assert deck[0]["mood"] == mood


def test_deck_builder_stamp_present():
    builder = DeckBuilder()
    deck = builder.generate_deck(count=1)
    assert deck[0]["stamp"].endswith("Z")
