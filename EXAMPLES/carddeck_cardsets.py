"""
Provide a CardDeck object and some utility methods using predefined cardset objects

Usage:
from carddeck import CardDeck
c = CardDeck(cardset, dealer_name)
"""
import random
from cardsets.cardset import CardSet  # generic type
from card import Card
# or choose one of the following
# from card_named_tuple import Card
# from card_dataclass import Card

CardList = list[Card]

class CardDeck:
    """
    A deck of 52 cards for playing standard card games
    """
    def __init__(self, cardset: CardSet, dealer_name: str):
        """
        CardDeck constructor

        :param dealer_name: Name of dealer as a string
        """
        self.dealer_name = dealer_name
        self.cardset = cardset
        self._make_deck()

    def _make_deck(self):
        self._cards = list()
        for suit in self.cardset.SUITS:
            for rank in self.cardset.RANKS:
                card = Card(rank, suit)
                self._cards.append(card)

    def draw(self) -> Card:
        """
        Retrieve next available card from deck.

        Raises IndexError when deck is empty.

        :return: One cards as a (rank, suit) tuple.
        """
        try:
            return self._cards.pop(0) #
        except IndexError:
            print("Sorry, no more cards")

    def draw_n(self, n) -> CardList:
        """
        Convenience method to draw N cards
        """
        cards: CardList = []
        for _ in range(n):
            cards.append(self.draw())
        return cards

    def shuffle(self):
        """
        Randomize the deck of cards

        :return: None
        """
        random.shuffle(self._cards)

    @property
    def dealer_name(self):  # getter property
        """
        Set/Retrieve the dealer.

        If invalid type is assigned, raises TypeError

        :return: Dealer as a string
        """
        return self._dealer_name

    @dealer_name.setter
    def dealer_name(self, value):  # setter property
        if isinstance(value, str):
            self._dealer_name = value
        else:
            raise TypeError("Dealer must be a string")

    @property
    def cards(self):
        """
        Retrieve cards

        :return:  tuple of remaining cards
        """
        return tuple(self._cards) # make it read-only

    def get_ranks(self):
        """
        Return ranks as a list

        :return:
        """
        return self.cardset.RANKS

    def get_suits(self):
        """
        Return suits as a list

        :return:
        """
        return self.cardset.SUITS


    def __len__(self):
        return len(self._cards)

    def __str__(self):
        my_type = type(self)
        my_name = my_type.__name__
        my_cardset_name = type(self.cardset).__name__
        return f"{my_cardset_name}/{len(self)} ({self.dealer_name})"

    def __repr__(self):
        my_type = type(self)
        my_name = my_type.__name__
        return f"""{my_name}("{self.dealer_name}")"""

    def __add__(self, other):
        my_type = type(self)
        tmp = my_type(self.dealer_name)
        tmp._cards = self._cards + other._cards
        return tmp

    def __eq__(self, other):
        return (
            self._dealer_name == other.dealer_name
            and
            self._cards == other._cards
        )


if __name__ == '__main__':
    from cardsets.french import FullFrench
    d = CardDeck(FullFrench(), "Mary")
    d.shuffle()
    print(d.cards)
