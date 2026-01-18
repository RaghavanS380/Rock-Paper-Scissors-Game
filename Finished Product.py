import random
possible_choices = ["Rock", "Paper", "Scissors"]
choice_picked_by_computer = random.choice(possible_choices)
score = {"User": 0, "Computer": 0}
choice_picked_by_user = input("Please enter 'Rock', 'Paper', or 'Scissors': ")
x = 3
while x != 0:
    if choice_picked_by_computer == "Rock":
        if choice_picked_by_user == "Rock":
            print(f"My guess was {choice_picked_by_computer}.")
            print("We got the same thing!")
            print(f"Score: {score}")
        if choice_picked_by_user == "Paper":
            print(f"My guess was {choice_picked_by_computer}.")
            print("You Won!")
            score["User"] += 1
            print(f"Score: {score}")
            decision = input("Enter 'Yes' or 'No' if you want to play again: ")
            if decision == "No":
                quit("Bye!")
        if choice_picked_by_user == "Scissors":
            print(f"My guess was {choice_picked_by_computer}.")
            print("You Lost!")
            score["Computer"] += 1
            print(f"Score: {score}")
            decision = input("Enter 'Yes' or 'No' if you want to play again: ")
            if decision == "No":
                quit("Bye!")
    if choice_picked_by_computer == "Paper":
        if choice_picked_by_user == "Rock":
            print(f"My guess was {choice_picked_by_computer}.")
            print("You Lost!")
            score["Computer"] += 1
            print(f"Score: {score}")
            decision = input("Enter 'Yes' or 'No' if you want to play again: ")
            if decision == "No":
                quit("Bye!")

        if choice_picked_by_user == "Paper":
            print(f"My guess was {choice_picked_by_computer}.")
            print("We got the same thing!")
            print(f"Score: {score}")
        if choice_picked_by_user == "Scissors":
            print(f"My guess was {choice_picked_by_computer}.")
            print("You Won!")
            score["User"] += 1
            print(f"Score: {score}")
            decision = input("Enter 'Yes' or 'No' if you want to play again: ")
            if decision == "No":
                quit("Bye!")
    if choice_picked_by_computer == "Scissors":
        if choice_picked_by_user == "Rock":
            print(f"My guess was {choice_picked_by_computer}.")
            print("You Won!")
            score["User"] += 1
            print(f"Score: {score}")
            decision = input("Enter 'Yes' or 'No' if you want to play again: ")
            if decision == "No":
                quit("Bye!")
        if choice_picked_by_user == "Paper":
            print(f"My guess was {choice_picked_by_computer}.")
            print("You Lost!")
            score["Computer"] += 1
            print(f"Score: {score}")
            decision = input("Enter 'Yes' or 'No' if you want to play again: ")
            if decision == "No":
                quit("Bye!")
        if choice_picked_by_user == "Scissors":
            print(f"My guess was {choice_picked_by_computer}.")
            print("We got the same thing!")
            print(f"Score: {score}")
    choice_picked_by_computer = random.choice(possible_choices)
    choice_picked_by_user = input("Please enter 'Rock', 'Paper', or 'Scissors': ")