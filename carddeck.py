import random
from playingcard import PlayingCard

class CardDeck:
    RANKS = "2 3 4 5 6 7 8 9 10 J Q K A".split()   #  class data
    SUITS = "Clubs Diamonds Hearts Spades".split()

    def __init__(self):
        self._cards = []
        self._create_deck()

    def _create_deck(self):
        for suit in self.SUITS:
            for rank in self.RANKS:
                card = PlayingCard(rank, suit)
                self._cards.append(card)
 
    @property
    def cards(self):
        return self._cards

    def shuffle(self):
        random.shuffle(self._cards)

    def draw(self):
        return self._cards.pop()

    def __len__(self):
        return len(self.cards)

    def __add__(self, other):
        new_deck  = type(self)()
        new_deck._cards = self._cards + other._cards
        return new_deck

    def __str__(self):
        my_type = type(self).__name__
        return f"{my_type}[{len(self)}]"

    def __repr__(self):
        my_type = type(self).__name__
        return f"{my_type}()"

    @classmethod
    def get_suits(cls):
        return cls.SUITS

if __name__ == "__main__":
    d1 = CardDeck()
    d2 = CardDeck()
    d1.shuffle()
    print(d1.cards)
    print()
    for _ in range(5):
        card = d1.draw()
        print(card)

    print(d1.cards)
    print(f"{len(d1) = }")
    d3 = d1 + d2
    print(f"{len(d3) = }")
    print(d1)
    print(repr(d1))
    print(f"{d1.get_suits() = }")
    print(f"{CardDeck.get_suits() = }")
    