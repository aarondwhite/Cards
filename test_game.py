from modules.card import Card
from modules.shoe import Shoe
from modules.discard_pile import Discard_Pile
from modules.hand import Hand

shoe = Shoe(5)
hand = Hand()
discard_pile = Discard_Pile()

for i in range(2):
    card = shoe.draw()
    hand.add_card(card)

print(hand.get_total(), hand.get_cards(), hand.get_faces())



for card_value in hand.get_card_values():
    discard_pile.discard(Card(card_value))

print(discard_pile.get_discarded())