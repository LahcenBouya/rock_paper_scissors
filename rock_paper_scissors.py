import random

#variables 
scissors_ascii="✂✂✂"
paper_ascii="📑📑📑"
rock_ascii="✊✊✊"

choices = ["rock", "paper", "scissors"]
computer_choice = random.choice(choices)

print("\nwelcome to the rock, paper, scissors game: ")
confirm = input("press enter to continue or type (help) for the rules help: ").lower()

if confirm == "help":
    print("""****Rules****
          1. you choose and the computer chooses
          2. rock smashes scissors => rock wins
          3. scissors cut paper => scissors win
          4. paper covers rock => paper wins""")

user_choice = input("Enter your choice (rock, paper, scissors): ").lower()

if user_choice not in choices:
    print("invalid choice, please run the program again and choose rock, paper, scissors.")
else:
    #display user choice in ascii
    if user_choice == "rock":
        print(f"\nyou chose:\n{rock_ascii}")
    elif user_choice == "paper":
        print(f"\nyou chose:\n{paper_ascii}")
    else:
        print(f"\nyou chose:\n{scissors_ascii}")
    
    #computer choice
    computer_choice = random.choice(choices)
    if computer_choice == "rock":
        print(f"\ncomputer chose:\n{rock_ascii}")
    elif computer_choice== "paper":
        print(f"\ncomputer chose:\n{paper_ascii}")
    else:
        print(f"\ncomputer chose:\n{scissors_ascii}")

    #determine the winner
    if user_choice == computer_choice:
        print("it's a tie!")
    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or
        (user_choice == "paper" and computer_choice == "rock")
        or
        (user_choice == "scissors" and computer_choice == "paper")):
        print(f"you win {user_choice} beats {computer_choice}")
    else:
        print(f"you lost {computer_choice} beats {user_choice}")