import numpy as np
from modules.card import Card
from collections import deque

class Hand:
    BLACKJACK = 21
    ACE = 'Ace'

    def __init__(self):
        self.cards = deque()
        self.faces = set()
        self.total = 0
        self.num_cards = 0
        self.hard_total = False
        self.bust = False
        self.blackjack_total = False
        self.ace_in_hand = False

    def add_card(self, card: Card) -> None:
        face, suit = card.get_card()

        self.cards.append(card.get_card_value())
        self.increment_num_cards()
        self.increment_total(card, face)
        self.add_face_to_faces(face)

    def get_cards(self) -> np.ndarray:
        return np.fromiter(
            [Card(card).get_card() for card in self.cards],
            dtype=object,
            count=self.get_num_cards()
        )

    def get_card_values(self) -> deque:
        return self.cards

    def increment_total(self, card: Card, face: str) -> None:
        if face == self.ACE and self.ACE in self.get_faces():
            card_total = 1
        else:
            card_total = card.get_card_total()
            
        self.total += card_total

    def get_total(self) -> int:
        return self.total

    def increment_num_cards(self) -> None:
        self.num_cards += 1

    def get_num_cards(self) -> int:
        return self.num_cards

    def add_face_to_faces(self, face: str) -> None:
        if face not in self.get_faces():
            self.faces.add(face)
            if face == self.ACE:
                self.ace_in_hand = True
        else:
            pass

    def get_faces(self) -> set:
        return self.faces

    def is_ace_in_hand(self) -> bool:
        return self.ace_in_hand

    def get_hard_total(self) -> bool:
        return self.hard_total
    
    def set_hard_total(self, hard_total: bool) -> None:
        self.hard_total = hard_total

    def get_bust(self) -> bool:
        return self.bust

    def set_bust(self, bust: bool) -> None:
        self.bust = bust

    def get_blackjack_total(self) -> bool:
        return self.blackjack_total

    def set_blackjack_total(self, blackjack_total: bool) -> None:
        self.blackjack_total = blackjack_total