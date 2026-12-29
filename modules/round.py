import numpy as np
from modules.card import Card
from modules.shoe import Shoe
from modules.seen_cards import Seen_Cards
from modules.discard_pile import Discard_Pile
from modules.player import Player

class Round:
    def __init__(
            self,
            players: dict[int, Player],
            shoe: Shoe,
            seen_cards: Seen_Cards,
            discard_pile: Discard_Pile
        ) -> None:
        self.players = players
        self.shoe = shoe
        self.seen_cards = seen_cards
        self.discard_pile = discard_pile

        self.start_new_hands()
        for i in range(2):
            self.deal_cards()

    # TODO: Implement seen_cards functionality to hand initializations and card draws

    def start_new_hands(self) -> None:
        for i in range(len(self.players)):
            self.players[i].start_new_hand()

    def deal_cards(self) -> None:
        for i in range(len(self.players)):
            card = self.shoe.draw()
            self.players[i].hand.add_card(card)
            self.seen_cards.set_seen(card)

    def discard_hands(self) -> None:
        for i in range(len(self.players)):
            for card_value in self.players[i].hand.get_card_values():
                self.discard_pile.discard(Card(card_value))

            self.players[i].reset_hand()

    def get_players(self) -> dict[int, Player]:
        return self.players

    def get_shoe(self) -> Shoe:
        return self.shoe

    def get_discard_pile(self) -> Discard_Pile:
        return self.discard_pile