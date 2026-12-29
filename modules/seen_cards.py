from modules.card import Card

class Seen_Cards:
    def __init__(self) -> None:
        self.seen = {}

    def set_seen(self, card: Card) -> None:
        card_tuple = card.get_card()

        if card_tuple not in self.get_seen():
            self.seen[card_tuple] = 1
        else:
            self.seen[card_tuple] += 1

    def get_seen(self) -> None:
        return self.seen