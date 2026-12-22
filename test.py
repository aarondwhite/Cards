from modules.card import Card
from modules.shoe import Shoe
from modules.discard_pile import Discard_Pile
from modules.hand import Hand


shoe = Shoe(2)
discard_pile = Discard_Pile()
card = shoe.draw()
print(f'Current card: ', card.get_card())
print(f'Currect cval: ', card.get_card_value())

discard_pile.discard(card)
card = shoe.draw()

print(f'Second card: ', card.get_card())
# print(f'Discarded card: ', discard_pile.get_discarded())

discard_pile.discard(card)
card = shoe.draw()

print(f'Third card: ', card.get_card())
print(f'Discarded cards: ', discard_pile.get_discarded())