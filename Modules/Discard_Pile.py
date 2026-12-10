import numpy as np
from Card import Card
from collections import deque

class Discard_Pile:
    def __init__(self) -> None:
        self.discarded = deque()

    def discard(self, card: Card) -> None:
        self.discarded.append(card.get_card_value())

    def get_discarded(self) -> np.ndarray:
        return np.fromiter([Card(card).get_card() for card in self.discarded], dtype=object)