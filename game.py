import random
card_numbers = {"A": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10, "J": 11, "Q": 12, "K": 13}
number_of_players = int(input("Enter number of players: "))
players = []
is_first_round = True

for player in range(number_of_players):
    this_player = {"cards": [], "points": 30, "name": f"Player {player + 1}"}
    for card in range(2):
        random_num = random.randint(0, len(card_numbers) - 1)
        this_player["cards"].append(list(card_numbers)[random_num])
    players.append(this_player)
print(players)
system_choice = random.randint(0, number_of_players - 1)
current_player = system_choice
first_player = players[system_choice]

while True:
    if is_first_round:
        print(f"{players[current_player]["name"]} will go first!")
    else:
        print(f"Player {players[current_player]["name"]} is next!")
    player_cards = players[current_player]["cards"]
    print(f"Card 1: {player_cards[0]}")
    print(f"Card 2: {player_cards[1]}")
    player_choice = input("Player's Choice: ")

    if player_cards[0] == player_cards[1]:
        match player_choice.lower():
            case "higher":
                player_input_point = int(input("Player's input point: "))
                system_draw = list(card_numbers)[random.randint(0, len(card_numbers) - 1)]
                print(f"System's Draw: {system_draw}")
                if card_numbers[player_cards[0]] < card_numbers[system_draw]:
                    print(f"Result: {players[current_player]["name"]} wins and win points will be added to his points.")
                    players[current_player]["points"] += player_input_point
                else:
                    print(f"Result: {players[current_player]["name"]} lose and points will be deducted to his points.")
                    players[current_player]["points"] -= player_input_point
            case "lower":
                player_input_point = int(input("Player's input point: "))
                system_draw = list(card_numbers)[random.randint(0, len(card_numbers) - 1)]
                print(f"System's Draw: {system_draw}")
                if card_numbers[player_cards[0]] > card_numbers[system_draw]:
                    print(f"Result: {players[current_player]["name"]} wins and win points will be added to his points.")
                    players[current_player]["points"] += player_input_point
                else:
                    print(f"Result: {players[current_player]["name"]} lose and points will be deducted to his points.")
                    players[current_player]["points"] -= player_input_point
            case _:
                print("Invalid choice.")
    else:
        match player_choice.lower():
            case "bet":
                player_input_point = int(input("Player's input point: "))
                system_draw = list(card_numbers)[random.randint(0, len(card_numbers) - 1)]
                print(f"System's Draw: {system_draw}")
                if card_numbers[player_cards[0]] > card_numbers[player_cards[1]]:
                    player_upper_bound = card_numbers[player_cards[0]]
                    player_lower_bound = card_numbers[player_cards[1]]
                else:
                    player_upper_bound = card_numbers[player_cards[1]]
                    player_lower_bound = card_numbers[player_cards[0]]
                if player_upper_bound >= card_numbers[system_draw] >= player_lower_bound:
                    print(f"Result: {players[current_player]["name"]} wins and points will be added to his points.")
                    players[current_player]["points"] += player_input_point
                else:
                    print(f"Result: {players[current_player]["name"]} lose and points will be deducted to his points.")
                    players[current_player]["points"] -= player_input_point
            case "refuse":
                print("Result: Next player...")
            case _:
                print("Invalid choice.")

    for player in players:
        if player["points"] <= 0:
            if player["name"] == first_player["name"]:
                if (current_player + 1) > len(players) - 1:
                    first_player = players[0]
                else:
                    first_player = players[current_player + 1]
            players.pop(current_player)

    if len(players) == 1:
        print()
        print(f"The winner is {players[0]["name"]}!")
        break
    current_player += 1

    if current_player > len(players) - 1:
        current_player = 0
    if players[current_player]["name"] == first_player["name"]:
        for player in players:
            for card in range(2):
                random_num = random.randint(0, len(card_numbers) - 1)
                player["cards"][card] = list(card_numbers)[random_num]
        print()
        print("Cards had been redrawn!")
    is_first_round = False
    print()