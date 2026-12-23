import numpy as np
from collections import deque
from modules.card import Card

class Deck():
    rng = np.random.default_rng()
    NUM_CARDS = Card.NUM_CARDS
    
    def __init__(self) -> None:
        self.card_list = self.rng.permutation(self.NUM_CARDS)

    def get_card_list(self) -> np.ndarray:
        return self.card_list

    def set_card_list(self, card_list: np.ndarray) -> None:
        self.card_list = card_list
