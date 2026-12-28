import numpy as np
from modules.card import Card
from collections import deque

class Hand:
    BLACKJACK = 21
    HARD_TOTAL_ADJUST = 10
    ACE = 'Ace'

    def __init__(self):
        self.cards = deque()
        self.faces = set()
        self.total = 0
        self.num_cards = 0
        self.natural_blackjack = False
        self.stay = False
        self.hard_total = False
        self.bust = False
        self.blackjack_total = False

    def add_card(self, card: Card) -> None:
        face, suit = card.get_card()

        self.add_face_to_faces(face)
        self.cards.append(card.get_card_value())
        self.increment_num_cards()
        self.increment_total(card)

    def get_cards(self) -> np.ndarray:
        return np.fromiter(
            [Card(card).get_card() for card in self.cards],
            dtype=object,
            count=self.get_num_cards()
        )

    def get_card_values(self) -> deque:
        return self.cards

    def increment_total(self, card: Card) -> None:
        face, suit = card.get_card()
        card_total = card.get_card_total()

        if self.ACE in self.get_faces() and not self.get_hard_total() and self.total + card_total > self.BLACKJACK:
            self.total -= self.HARD_TOTAL_ADJUST
            self.set_hard_total(True)
        elif face == self.ACE and self.get_hard_total():
            card_total -= self.HARD_TOTAL_ADJUST
            
        self.total += card_total

        self.check_bust()

    def check_bust(self) -> None:
        if self.total > self.BLACKJACK:
            self.set_bust(True)
        else:
            pass

    def get_total(self) -> int:
        return self.total

    def increment_num_cards(self) -> None:
        self.num_cards += 1

    def get_num_cards(self) -> int:
        return self.num_cards

    def get_natural_blackjack(self) -> bool:
        return self.natural_blackjack

    def set_natural_blackjack(self, natural_blackjack: bool) -> None:
        self.natural_blackjack = natural_blackjack

    def add_face_to_faces(self, face: str) -> None:
        if face not in self.get_faces():
            self.faces.add(face)
        else:
            pass

    def get_faces(self) -> set:
        return self.faces

    def get_stay(self) -> bool:
        return self.stay

    def set_stay(self, stay: bool) -> None:
        self.stay = stay
    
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