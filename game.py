def game():
    while True:
        player1 = input("Player 1, enter a choice (rock, paper, scissors): ")
        while player1 not in ["rock", "paper", "scissors"]:
            player1 = input("Invalid input. Player 1, enter a choice (rock, paper, scissors): ")

        player2 = input("Player 2, enter a choice (rock, paper, scissors): ")
        while player2 not in ["rock", "paper", "scissors"]:
            player2 = input("Invalid input. Player 2, enter a choice (rock, paper, scissors): ")

        print(f"\nPlayer 1 choose {player1}, Player 2 choose {player2}.\n")

        if player1 == player2:
            print(f"Both players selected {player1}. It's a tie!")
        elif player1 == "rock":
            if player2 == "scissors":
                print("Rock smashes scissors! Player 1 wins!")
            else:
                print("Paper covers rock! Player 2 wins.")
        elif player1 == "paper":
            if player2 == "rock":
                print("Paper covers rock! Player 1 wins!")
            else:
                print("Scissors cuts paper! Player 2 wins.")
        elif player1 == "scissors":
            if player2 == "paper":
                print("Scissors cuts paper! Player 1 wins!")
            else:
                print("Rock smashes scissors! Player 2 wins.")

        play_again = input("Play again? (yes/no): ")
        while play_again not in ["yes", "no"]:
            play_again = input("Invalid input. Play again? (yes/no): ")
        if play_again == "no":
            print("Thank you for playing!...")
            break
game()