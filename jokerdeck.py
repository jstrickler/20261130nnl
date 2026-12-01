from playingcard import PlayingCard
from carddeck import CardDeck

class JokerDeck(CardDeck):
    def _create_deck(self):
        super()._create_deck()  # search for method in parents, etc.
        for joker_number in 1, 2:
            card = PlayingCard(f"Joker-{joker_number}", "*** JOKER ***")
            self._cards.append(card)

if __name__ == "__main__":
    j1 = JokerDeck()
    j2 = JokerDeck()

    j1.shuffle()
    print(j1.cards)
    print(f"{len(j1) = }")
    for _ in range(5):
        print(j1.draw())
