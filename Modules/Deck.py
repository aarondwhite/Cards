import numpy as np
from collections import deque
from Card import Card

class Deck():
    rng = np.random.default_rng()
    NUM_CARDS = Card.NUM_CARDS
    
    def __init__(self) -> None:
        self.card_list = self.rng.permutation(self.NUM_CARDS)

    def get_card_list(self) -> np.ndarray:
        return self.card_list

    # TODO: Should these two just be left to Shoe?
    # TODO: Leaning toward yes
    def draw(self):
        pass

    def shuffle_deck(self):
        pass