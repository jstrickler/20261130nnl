class PlayingCard:    # inherits from class 'object'
    def __init__(self, rank, suit):
        self._rank = rank  # instance variable .rank
        self._suit = suit

    @property
    def rank(self):  # getter property
        return self._rank

    @rank.setter
    def rank(self, value):  # setter property
        if isinstance(value, str):
            self._rank = value
        else:
            raise TypeError("rank must be a string")

    @property
    def suit(self):
        return self._suit
    
    @suit.setter
    def suit(self, value):
        self._suit = value

    def __str__(self):
        return f"{self.rank}-{self.suit}"

    def __repr__(self):
         return f"PlayingCard('{self.rank}', '{self.suit}')"

if __name__ == "__main__":
    c1 = PlayingCard('8', 'Diamonds')
    print(f"{c1 = }")  # __repr__()
    print(c1)   # __str__()
    print(f"{repr(c1) = }")

    c2 = PlayingCard('J', 'Hearts')
    # print(f"{c1.get_rank() = }")      #   PlayingCard.get_rank(c1)
    print(f"{c1.rank = }")   # calls getter version of rank method
    c1.rank = "10"  # calls setter version of rank method
    print(f"{c1.rank = }")
    print(f"{c2 = }")
    print(f"{c1 = !s}")  # __repr__()


    
    

