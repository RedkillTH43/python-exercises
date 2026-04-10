# Imports the random library
import random

# Declares collection of cards and their value as well as players
card_numbers = {"A": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10, "J": 11, "Q": 12, "K": 13}
players = []

# Declares initial variable
is_first_round = True

# Asks user for number of players
number_of_players = int(input("Enter number of players: "))

# Loops through the number of players
for player in range(number_of_players):
    # Creates a player dictionary with its own cards, points, and name
    this_player = {"cards": [], "points": 30, "name": f"Player {player + 1}"}

    # Creates 2 random cards for the current player being created
    for card in range(2):
        # Chooses a random number from 0 to 12
        random_num = random.randint(0, len(card_numbers) - 1)

        # Adds the random card to the player's cards
        this_player["cards"].append(list(card_numbers)[random_num])

    # Adds the current player to the players list
    players.append(this_player)

# Chooses a random number from 0 to the number of players - 1
system_choice = random.randint(0, number_of_players - 1)

# Assigns the current player to the system choice
current_player = system_choice

# Assigns the current player as the first player
first_player = players[system_choice]

# Loops indefinitely until the game finishes
while True:
    # Checks if the current round is the first round
    if is_first_round:
        # Prints current player
        print(f"{players[current_player]["name"]} will go first!")

    # Checks if the current round is not the first round
    else:
        # Prints next player
        print(f"Player {players[current_player]["name"]} is next!")

    # Stores the current player's cards to player cards
    player_cards = players[current_player]["cards"]

    # Prints current player's cards
    print(f"Card 1: {player_cards[0]}")
    print(f"Card 2: {player_cards[1]}")

    # Asks user for their choice
    player_choice = input("Player's Choice: ")

    # Checks if the cards of the player is equal
    if player_cards[0] == player_cards[1]:
        # Checks player choice and processes it accordingly
        match player_choice.lower():
            # Checks if choice is higher
            case "higher":
                # Asks player for their input point
                player_input_point = int(input("Player's input point: "))

                # System chooses a random card
                system_draw = list(card_numbers)[random.randint(0, len(card_numbers) - 1)]

                # Prints random card chosen by the system
                print(f"System's Draw: {system_draw}")

                # Checks if the card of the player is less than the card of the system
                if card_numbers[player_cards[0]] < card_numbers[system_draw]:
                    # Prints win message
                    print(f"Result: {players[current_player]["name"]} wins and win points will be added to his points.")

                    # Adds player's input point to their current points
                    players[current_player]["points"] += player_input_point

                # Checks if card of the player is greater than card of the system
                else:
                    # Prints lose message
                    print(f"Result: {players[current_player]["name"]} lose and points will be deducted to his points.")

                    # Subtracts player's input point to their current points
                    players[current_player]["points"] -= player_input_point

            # Checks if choice is lower
            case "lower":
                # Asks player for their input point
                player_input_point = int(input("Player's input point: "))

                # System chooses a random card
                system_draw = list(card_numbers)[random.randint(0, len(card_numbers) - 1)]

                # Prints random card chosen by the system
                print(f"System's Draw: {system_draw}")

                # Checks if the card of the player is greater than the card of the system
                if card_numbers[player_cards[0]] > card_numbers[system_draw]:
                    # Prints win message
                    print(f"Result: {players[current_player]["name"]} wins and win points will be added to his points.")

                    # Adds player's input point to their current points
                    players[current_player]["points"] += player_input_point

                # Checks if card of the player is less than card of the system
                else:
                    # Prints lose message
                    print(f"Result: {players[current_player]["name"]} lose and points will be deducted to his points.")

                    # Subtracts player's input point to their current points
                    players[current_player]["points"] -= player_input_point

            # Checks if invalid choice
            case _:
                print("Invalid choice.")

    # Checks if player's cards are not equal
    else:
        # Checks player's choice and processes it accordingly
        match player_choice.lower():
            # Checks if choice is bet
            case "bet":
                # Asks player for their input point
                player_input_point = int(input("Player's input point: "))

                # System chooses a random card
                system_draw = list(card_numbers)[random.randint(0, len(card_numbers) - 1)]

                # Prints random card chosen by the system
                print(f"System's Draw: {system_draw}")

                # Checks if current player's first card is greater than their second card
                if card_numbers[player_cards[0]] > card_numbers[player_cards[1]]:
                    # Assigns the first card as upper bound and second card as lower bound
                    player_upper_bound = card_numbers[player_cards[0]]
                    player_lower_bound = card_numbers[player_cards[1]]

                # Checks if current player's first card is less than their second card
                else:
                    # Assigns the second card as upper bound and first card as lower bound
                    player_upper_bound = card_numbers[player_cards[1]]
                    player_lower_bound = card_numbers[player_cards[0]]

                # Checks if random card chosen by the system is in between the player's cards
                if player_upper_bound >= card_numbers[system_draw] >= player_lower_bound:
                    # Prints win message
                    print(f"Result: {players[current_player]["name"]} wins and points will be added to his points.")

                    # Adds player's input point to their current points
                    players[current_player]["points"] += player_input_point

                # Checks if random card chosen by the system is not in between the player's cards
                else:
                    # Prints lose message
                    print(f"Result: {players[current_player]["name"]} lose and points will be deducted to his points.")

                    # Subtracts player's input point to their current points
                    players[current_player]["points"] -= player_input_point

            # Checks if choice is refuse
            case "refuse":
                # Prints message and skips
                print("Result: Next player...")

            # Checks if choice is invalid
            case _:
                print("Invalid choice.")

    # Loops through each player in players list
    for player in players:
        # Checks if player has less than or equal to 0 points
        if player["points"] <= 0:
            # Checks if that player's name is the same as the first player's name
            if player["name"] == first_player["name"]:
                # Checks if the next player goes beyond the list
                if (current_player + 1) > len(players) - 1:
                    # Make the first person in the list as the first player
                    first_player = players[0]

                # Checks if next player does not go beyond the list
                else:
                    # Make the next player in the list as the first player
                    first_player = players[current_player + 1]

            # Remove the current player
            players.pop(current_player)

    # Checks if there is only one player left
    if len(players) == 1:
        print()

        # Prints winner
        print(f"The winner is {players[0]["name"]}!")
        break

    # Adds 1 to current player to become next player
    current_player += 1

    # Checks if current player goes beyond the list of players
    if current_player > len(players) - 1:
        # Change the current player as the first player in the list
        current_player = 0

    # Check if current player's name is equal to the first player's name
    if players[current_player]["name"] == first_player["name"]:
        # Loop through each player in players list
        for player in players:
            # Make 2 cards
            for card in range(2):
                # Choose a random number from 0 to 12
                random_num = random.randint(0, len(card_numbers) - 1)

                # Assigns a random card to the current player in the loop
                player["cards"][card] = list(card_numbers)[random_num]
        print()

        # Prints message as cards being replaced
        print("Cards had been redrawn!")

    # Change first round to false
    is_first_round = False
    print()