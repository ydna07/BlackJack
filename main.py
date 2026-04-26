from deck import random_shuffle
from game import initial_round, player_turn, house_turn
from hand import compute_hand

d = random_shuffle()
house = []
player = []

game_over = initial_round(d, house, player)

if not game_over:
  game_over = player_turn(d, player)

if not game_over:
  game_over = house_turn(d, house)

if not game_over:
  p = compute_hand(player)
  h = compute_hand(house)

  if p > h:
    print("Player Wins")

  elif p < h:
    print("House Wins")

  else:
    print('Tie!')

if __name__ == '__main__':
    main()