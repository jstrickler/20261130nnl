from abc import ABC, abstractmethod
from cardsets.cardset import CardSet

class SpanishBase(CardSet):
    """
     Represent a Spanish card pack with ranks and standard suits
    """
    @property
    def SUITS(self):
        return 'Coins Cups Swords Clubs'.split()


class FullSpanish(SpanishBase):
    """
     Represent a full Spanish-style card pack with ranks and suits
    """
    @property
    def RANKS(self):
        return '2 3 4 5 6 7 8 9 Jack Cavalier King Ace'.split()


class StandardSpanish(SpanishBase):
    """
     Represent ranks and suit for a Stripped Spanish-suited card pack
    """
    @property
    def RANKS(self):
        return '2 3 4 5 6 7 Jack Cavalier King Ace'.split()

