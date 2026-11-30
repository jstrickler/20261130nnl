from abc import ABC, abstractmethod
from .cardset import CardSet

class FrenchBase(CardSet):
    """
     Represent a French card pack with ranks and standard suits
    """
    @property
    def SUITS(self):
        return 'Clubs Diamonds Hearts Spades'.split()


class FullFrench(FrenchBase):
    """
     Represent a French-style card pack with ranks and suits
    """
    @property
    def RANKS(self):
        return '2 3 4 5 6 7 8 9 10 Jack Queen King Ace'.split()


class StrippedFrench24(FrenchBase):
    """
     Represent ranks and suit for a Stripped French-suited card pack
    """
    @property
    def RANKS(self):
        return '9 10 Jack Queen King Ace'.split()

class StrippedFrench32(FrenchBase):
    """
     Represent ranks and suit for a Stripped French-suited card pack
    """
    @property
    def RANKS(self):
        return '7 8 9 10 Jack Queen King Ace'.split()

class StrippedFrench36(FrenchBase):
    """
     Represent ranks and suit for a Stripped French-suited card pack
    """
    @property
    def RANKS(self):
        return '6 7 8 9 10 Jack Queen King Ace'.split()

class StrippedFrench40(FrenchBase):
    """
     Represent ranks and suit for a Stripped French-suited card pack
    """
    @property
    def RANKS(self):
        return '2 3 4 5 6 7 Jack Queen King Ace'.split()

        
if __name__ == "__main__":
    fr = FullFrench(4)
    print(f"{fr.RANKS = }")    
    print(f"{fr.SUITS = }")
    