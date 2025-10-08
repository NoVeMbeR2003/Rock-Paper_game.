import random
import time
import sys

def slow_print(a, delay=0.05):
    for char in a:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)

slow_print("Welcome to our 'rock, paper, scissors' game!\n")

options = ["rock", "paper", "scissors"]
user_choice = input("Please choose 'rock', 'paper', or 'scissors': ").lower()

# Handle invalid input
if user_choice not in options:
    print("Invalid choice! Please type rock, paper, or scissors.")
    sys.exit()

# Computer's turn with suspense
print("\nComputer is choosing", end="")
for _ in range(3):
    time.sleep(0.5)
    print(".", end="")
print()

computer_choice = random.choice(options)

# Show choices
print(f"\nYou chose: {user_choice}")
print(f"Computer chose: {computer_choice}\n")

# Determine winner
if computer_choice == user_choice:
    print("It's a tie!")
elif user_choice == "rock" and computer_choice == "scissors":
    print("You win! Rock crushes scissors.")
elif user_choice == "paper" and computer_choice == "rock":
    print("You win! Paper covers rock.")
elif user_choice == "scissors" and computer_choice == "paper":
    print("You win! Scissors cut paper.")
else:
    print(f"You lose! {computer_choice.capitalize()} beats {user_choice}.")
