import numpy as np
from Card import Card
from Deck import Deck
from collections import deque

class Shoe:
    rng = np.random.default_rng()
    NUM_CARDS = Card.NUM_CARDS

    def __init__(self, num_decks: int) -> None:
        self.num_decks = num_decks

        decks_list = [Deck().get_card_list() for deck in range(self.num_decks)]

        combined_cards = np.concatenate(decks_list)
        self.shuffle_deck(combined_cards)

    def draw(self) -> Card:
        card_value = self.cards.popleft()
        card = Card(card_value=card_value)
        return card

    def shuffle_deck(self, combined_cards: np.ndarray) -> None:
        self.rng.shuffle(combined_cards)
        self.cards = deque(combined_cards.tolist())