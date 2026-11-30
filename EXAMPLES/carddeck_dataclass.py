"""
Provide a CardDeck object and some utility methods

Usage:
from carddeck import CardDeck
c = CardDeck("Dealer-Name")
"""
from dataclasses import dataclass, field
import random
from card_dataclass import Card

CardList = list[Card]

@dataclass
class CardDeck:
    """
    A deck of 52 cards for playing standard card games
    """
    # def __new__(): pass
    RANKS = '2 3 4 5 6 7 8 9 10 J Q K A'.split()
    CLUB = '\u2663\uFE0F'  #  FE0F converts chars to emoji
    DIAMOND = '\u2666\uFE0F'
    HEART = '\u2665\uFE0F'
    SPADE = '\u2660\uFE0F'
    SUITS = CLUB, DIAMOND, HEART, SPADE

    dealer_name: str
    cards: CardList = field(default_factory=list, init=False)

    def __post_init__(self):
        for suit in self.SUITS:
            for rank in self.RANKS:
                card = Card(rank, suit)
                self.cards.append(card)

    def draw(self) -> Card:
        """
        Retrieve next available card from deck.

        Raises IndexError when deck is empty.

        :return: One cards as a (rank, suit) tuple.
        """
        try:
            return self.cards.pop(0) #
        except IndexError:
            raise TypeError("Sorry, no more cards")

    def shuffle(self):
        """
        Randomize the deck of cards

        :return: None
        """
        random.shuffle(self.cards)

    @classmethod
    def get_ranks(cls):
        """
        Return ranks as a list

        :return:
        """
        return cls.RANKS

    def __len__(self):
        return len(self.cards)

    def __str__(self):
        my_type = type(self)
        my_name = my_type.__name__
        return f"{my_name}:{self.dealer_name}/{len(self)}"

if __name__ == '__main__':
    d = CardDeck("Mary")
    d.shuffle()
    print(f"{d = }")
    print(f"{d = !s}")
    print(f"{len(d) = }")
    for _ in range(5):
        print(d.draw())
