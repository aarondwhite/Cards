import numpy as np
from modules.card import Card
from collections import deque

class Discard_Pile:
    def __init__(self) -> None:
        self.discarded = deque()
        self.num_discarded = 0

    def discard(self, card: Card) -> None:
        self.discarded.append(card.get_card_value())
        self.incremenet_num_discarded()

    def get_discarded(self) -> np.ndarray:
        return np.fromiter(
            [Card(card).get_card() for card in self.discarded],
            dtype=object,
            count=self.get_num_discarded()
        )
    
    def reset_discarded(self) -> None:
        self.discarded = deque()

    def get_num_discarded(self) -> int:
        return self.num_discarded

    def incremenet_num_discarded(self) -> None:
        self.num_discarded += 1

    def reset_num_discarded(self) -> None:
        self.num_discarded = 0
