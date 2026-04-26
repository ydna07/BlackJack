from deck import random_shuffle, deal_card

def compute_hand(player):
  d = {'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'J':10,'Q':10,'K':10,'A':11}
  res = 0
  ace = 0
  for i in player:
    rank = i[2:]
    res += d[rank]
    if rank == 'A':
      ace += 1

  while res > 21 and ace > 0:
    res -= 10
    ace -= 1
  return res

def print_hand(name, hand):
  print(name + ':', end = ' ')
  for i in hand:
    print(i, end = ' ')
  print(f"  Sum: {compute_hand(hand)}")


if __name__ == '__main__':
    s1 = ['♠ 7', '♥ 3', '♣ 2']
    print_hand('Test1', s1)