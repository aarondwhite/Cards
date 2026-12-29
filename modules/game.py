import numpy as np
from modules.card import Card
from modules.shoe import Shoe
from modules.seen_cards import Seen_Cards
from modules.discard_pile import Discard_Pile
from modules.player import Player

class Game:
    def __init__(self, num_players: int, num_decks: int) -> None:
        self.num_players = num_players
        self.num_decks = num_decks
        self.set_players()
        self.set_shoe(num_decks)
        self.set_seen_cards()
        self.set_discard_pile()
        self.index_turn = 0

    def set_num_players(self, num_players: int) -> None:
        self.num_players = num_players

    def get_num_players(self) -> int:
        return self.num_players

    def set_players(self) -> None:
        self.players = {
            i: Player() for i in range(self.num_players)
        }

    def get_players(self) -> dict[int, Player]:
        return self.players

    def set_shoe(self, num_decks: int) -> None:
        self.shoe = Shoe(num_decks)

    def get_shoe(self) -> Shoe:
        return self.shoe

    def set_seen_cards(self) -> None:
        self.seen_cards = Seen_Cards()
    
    def get_seen_cards(self) -> Seen_Cards:
        return self.seen_cards

    def set_discard_pile(self) -> None:
        self.discard_pile = Discard_Pile()

    def get_discard_pile(self) -> Discard_Pile:
        return self.discard_pile

    def incremenet_turn(self) -> None:
        self.index_turn += 1

    def reset_turn(self) -> None:
        self.index_turn = 0