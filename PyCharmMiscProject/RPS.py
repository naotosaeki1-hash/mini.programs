from random import choice

robot = ["Rock", "Paper", "Scissors"]

def choose_rounds():
    while True:
        rounds = int(input("How many rounds would you like to play? 3 or 5: "))
        if rounds in [3,5]:
            return rounds
        else:
            print("invalid choice")

def get_player_choice():
    player = input("Rock, Paper, Scissors... ").capitalize()
    return player

def get_robot_choice():
    return choice(robot)

def determine_winner(player, robot_choice):
    if player == robot_choice:
        return "tie"
    elif (player == "Rock" and robot_choice == "Scissors") or \
        (player == "Paper" and robot_choice == "Rock") or \
        (player == "Scissors" and robot_choice == "Paper"):
        return "win"
    else:
        return "lose"

def game():
    wins = 0
    rounds_count = 0
    rounds = choose_rounds()
    while rounds_count < rounds:
        player = get_player_choice()
        if player not in robot:
            print("invalid choice")
            continue

        robot_choice = get_robot_choice()
        print("Robot:", robot_choice)
        result = determine_winner(player, robot_choice)
        if result == "tie":
            print("It's a tie!")
        elif result == "win":
            print("You win!")
            wins+=1
        elif result == "lose":
            print("You lose!")

        rounds_count+=1

    if wins==1:
        print(f"You won {wins} time out of {rounds}.")
    else:
        print(f"You won {wins} times out of {rounds}.")

game()