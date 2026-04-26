import random

suits= ['♣', '♠', '♦', '♥']

def random_shuffle():
  suits= ['♣', '♠', '♦', '♥']
  values = ['2','3','4','5','6','7','8','9','10','J','Q','K','A']
  deck = []

  for i in suits:
    for j in values:
      deck.append(i + ' ' + j)

  random.shuffle(deck)

  return deck


def deal_card(deck, player):
  card = deck.pop()
  player.append(card)


if __name__ == '__main__':
    deck = random_shuffle()
    print(f"Deck has {len(deck)} cards")
    print(f"Top 5: {deck[:5]}")

    hand = []
    deal_card(deck,hand)
    deal_card(deck,hand)
    print("Hand ", hand)
    print(f"Deck now has {len(deck)} cards")


