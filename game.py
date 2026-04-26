from deck import random_shuffle, deal_card
from hand import compute_hand, print_hand

def initial_round(deck, player, house):
  deal_card(deck, player)
  deal_card(deck, house)
  deal_card(deck, player)
  deal_card(deck, house)

  print_hand('House', house)
  print_hand('Player', player)

  if compute_hand(house) == 21:
    print('BlackJack, House wins')
    return True

  if compute_hand(player) == 21:
    print('BlackJack, Player wins')
    return True
  return False

def player_turn(deck, player):
  answer = input('Hit or Stand')
  while answer == 'y':
    deal_card(deck, player)
    print_hand('Player', player)

    if compute_hand(player) > 21:
      print("Bust, House wins")
      return True

    answer = input("Hit or Stand")
  return False

def house_turn(deck, house):
  answer = input('Hit or Stand')
  while compute_hand(house) < 17:
    deal_card(deck, house)
    print_hand('House', house)

    if compute_hand(house) > 21:
      print("Bust, Player wins")
      return True
  return False

