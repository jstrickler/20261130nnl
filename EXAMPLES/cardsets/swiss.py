from abc import ABC, abstractmethod
from cardsets.cardset import CardSet

class SwissBase(CardSet):
    """
     Represent a Swiss card pack with ranks and standard suits
    """
    @property
    def SUITS(self):
        return 'Acorns Shields Roses Bells'.split()

class Jass(SwissBase):
    """
     Represent a Jass Swiss-suited card pack
    """
    @property
    def RANKS(self):
        return '6 7 8 9 Banner Unter Ober King Ace'.split()

