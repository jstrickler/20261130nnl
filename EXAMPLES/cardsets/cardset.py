"""
    Provide ranks and suits for one card pack, such as standard French-suited cards: suits are Clubs, Diamonds, Hearts, and Spades, with ranks being 2-10 plus Jack, Queen, King, Ace
"""
from abc import ABC, abstractmethod
class CardSet(ABC):
    """
     This class must provide two iterable properties:
     SUITS must be a property returning an iterable of suit names
     RANKS must be a property returning an iterable of rank names
    """
    def __init__(self, num_jokers=0, ace_high=True):
        if not -1 < num_jokers < 7:
            raise ValueError("Joker count must be from 0 to 6, inclusive")
        self.JOKER_COUNT = num_jokers

    @property
    @abstractmethod
    def RANKS(self):
        return []

    @property
    @abstractmethod
    def SUITS(self):
        return []
