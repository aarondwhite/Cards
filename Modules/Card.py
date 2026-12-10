

class Card:
    NUM_CARDS = 52
    CARD_DIVISOR = 13
    CARD_FACES = ['Ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King']
    CARD_SUITS = ['Spades', 'Hearts', 'Diamonds', 'Clubs']

    FACES = {value: face for value, face in enumerate(CARD_FACES)}
    SUITS = {value: suit for value, suit in enumerate(CARD_SUITS)}

    def __init__(self, card_value: int) -> None:
        self.face = self.FACES[card_value % self.CARD_DIVISOR]
        self.suit = self.SUITS[card_value // self.CARD_DIVISOR]

    def get_card(self) -> tuple[str, str]:
        return self.face, self.suit

    def get_card_value(self) -> int:
        suit_index = self.CARD_SUITS.index(self.suit)
        face_index = self.CARD_FACES.index(self.face)
        return (self.CARD_DIVISOR * suit_index) + face_index

    # TODO: Do we need this? Isn't this basically just the draw feature
    # TODO: from Deck/Shoe?
    # def get_next_card(self):
    #     return self.next_card.get_card()