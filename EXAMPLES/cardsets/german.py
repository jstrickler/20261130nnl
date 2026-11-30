from abc import ABC, abstractmethod
from cardsets.cardset import CardSet

class GermanBase(CardSet):
    """
     Represent a German card pack with standard suits
    """
    @property
    def SUITS(self):
        return 'Acorns Leaves Hearts Bells'.split()


class FullGerman(GermanBase):
    """
     Represent a Full German-suited card pack
    """
    @property
    def RANKS(self):
        return '6 7 8 9 10 Unter Ober King Ace'.split()

class StandardGerman(GermanBase):
    """
     Represent ranks and suit for a Standard German-suited card pack
    """
    @property
    def RANKS(self):
        return '7 8 9 10 Unter Ober King Ace'.split()

class StrippedGerman(GermanBase):
    """
     Represent ranks and suit for a Stripped German-suited card pack
    """
    @property
    def RANKS(self):
        return '9 10 Jack Queen King Ace'.split()

