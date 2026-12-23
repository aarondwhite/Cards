import numpy as np
from modules.card import Card
from modules.hand import Hand

class Player:
    def __init__(self) -> None:
        self.stay = False
        self.is_dealer = False

    def start_new_hand(self) -> None:
        self.hand = Hand()

    def get_hand(self) -> Hand:
        return self.hand

    def reset_hand(self) -> None:
        self.hand = None

    def hit(self, card: Card) -> None:
        self.hand.add_card(card)

    def stay(self) -> None:
        self.stay = True