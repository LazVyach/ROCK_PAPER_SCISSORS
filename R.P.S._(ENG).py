import os
import random
os.system("")
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"
print(f"{CYAN}WELCOME TO THE GAME ROCK, PAPER, SCISSORS{RESET}")
print("Choose your move: Rock, Paper, or Scissors. (Write with a capital letter)")
while True:
    a = 'Rock'
    b = 'Scissors'
    c = 'Paper'
    user_choice = input("Enter your move: ")
    if user_choice not in [a, b, c]:
        print("Incorrect input")
        continue
    computer_choice = random.choice([a, b, c])
    print("The computer chose:")
    print(computer_choice)
    if user_choice == computer_choice:
        print("Draw!")
    elif (user_choice == a and computer_choice == b) or \
         (user_choice == b and computer_choice == c) or \
         (user_choice == c and computer_choice == a):
        print("You won!")
    else:
        print("The computer won!")
    
    
