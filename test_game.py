from modules.card import Card
from modules.shoe import Shoe
from modules.discard_pile import Discard_Pile
from modules.player import Player
from modules.hand import Hand
from modules.game import Game
from modules.round import Round

num_players = 2
num_decks = 2
game = Game(num_players, num_decks)
round = Round(game.get_players(), game.get_shoe(), game.get_seen_cards(), game.get_discard_pile())
for i in range(game.get_num_players()):
    hand = round.get_players()[i].get_hand()
    # print(f'Player {i}: {hand.get_cards()}  Total: {hand.get_total()}')

for i in range(game.get_num_players()):
    for j in range(2):
        card = round.get_shoe().draw()
        game.get_seen_cards().set_seen(card)
        hand = round.get_players()[i].get_hand()
        hand.add_card(card)
    print(f'Player {i}: {hand.get_cards()}  Total: {hand.get_total()}')

round.discard_hands()

print('\n*****HANDS DISCARDED*****\n')

print('Discard Pile:')
print(game.get_discard_pile().get_discarded())

print('\nSeen Cards:')
print(game.get_seen_cards().get_seen())