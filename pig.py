import random

def roll():
    return random.randint(1, 6)

while True:
    players = input("Enter number of players (2-4): ")
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 4:
            break
        else:
            print("Must be between 2-4 players.")
    else:
        print("Invalid, try again.")

max_score = 50
player_score = [0 for _ in range(players)]

while max(player_score) < max_score:
    for player_idx in range(players):
        print(f"\nPlayer {player_idx + 1}'s turn!")
        current_score = 0

        while True:
            should_roll = input("Would you like to roll? (y): ")
            if should_roll.lower() != "y":
                break

            value = roll()
            if value == 1:
                print("You rolled a 1! Turn over, no points scored.")
                current_score = 0
                break
            else:
                current_score += value
                print(f"You rolled: {value} | Turn score: {current_score}")

        player_score[player_idx] += current_score  # fixed +=
        print(f"Your total score is: {player_score[player_idx]}")

winner = player_score.index(max(player_score)) + 1
print(f"\nPlayer {winner} wins with a score of {max(player_score)}!")