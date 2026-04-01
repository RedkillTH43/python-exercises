import random
card_numbers = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
number_of_players = int(input("Enter number of players: "))
players = []
for player in range(number_of_players):
    players.append({"cards": [card_numbers[random.randint(0, len(card_numbers)-1)] for i in range(2)]})
print(f"Player {random.randint(0, number_of_players - 1)} will go first!")

while True:
    print(f"Card 1: {players[0]['cards'][0]}")
    print(f"Card 2: {players[0]['cards'][1]}")
    player_choice = input("Player's Choice: ")
    player_input_point = int(input("Player's input point: "))
    system_draw = card_numbers[random.randint(0, 12)]
    match player_choice.lower():
        case "bet":
            pass