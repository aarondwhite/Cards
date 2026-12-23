import numpy as np
from modules.card import Card
from modules.deck import Deck
from collections import deque

class Shoe:
    rng = np.random.default_rng()
    NUM_CARDS = Card.NUM_CARDS

    def __init__(self, num_decks: int) -> None:
        self.num_decks = num_decks

        decks_list = np.fromiter(
            [Deck().get_card_list() for deck in range(self.get_num_decks())],
            dtype=object,
            count=self.get_num_decks()
        )

        combined_cards = np.concatenate(decks_list)
        self.shuffle_deck(combined_cards)

    def draw(self) -> Card:
        card_value = self.card_values.popleft()
        card = Card(card_value=card_value)
        return card

    def shuffle_deck(self, combined_cards: np.ndarray) -> None:
        self.rng.shuffle(combined_cards)
        self.card_values = deque(combined_cards.tolist())

    def get_num_decks(self) -> int:
        return self.num_decks

    def set_num_decks(self, num_decks: int) -> None:
        self.num_decks = num_decks

    def get_card_values(self) -> deque:
        return self.card_values
