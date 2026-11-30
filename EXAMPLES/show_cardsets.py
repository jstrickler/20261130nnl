from carddeck_cardsets import CardDeck
from cardsets import french, german, swiss, spanish

all_cardsets = []

fr_full = french.FullFrench(2)
fr_stripped24 = french.StrippedFrench24(2)
fr_stripped32 = french.StrippedFrench32(2)
fr_stripped36 = french.StrippedFrench36(2)
fr_stripped40 = french.StrippedFrench40(2)

all_cardsets.extend((fr_full, fr_stripped24, fr_stripped32, fr_stripped36, fr_stripped40))

de_full = german.FullGerman(0)
de_standard = german.StandardGerman()
de_stripped = german.StrippedGerman()

all_cardsets.extend((de_full, de_standard, de_stripped))

sw_jass = swiss.Jass(0)
all_cardsets.append(sw_jass)

es_full = spanish.FullSpanish(2)
es_standard = spanish.StandardSpanish(0)

all_cardsets.extend((es_full, es_standard))

for cardset in all_cardsets:
    deck = CardDeck(cardset, "Test Dealer")
    print(deck)
    print(deck.cards)
    print()
    print(f"{deck.get_ranks() = }")
    print(f"{deck.get_suits() = }")
    print('-' * 60)
    
