import random

choices = ["rock", "paper", "scissors"]
user_score = 0
comp_score = 0

print("=== ROCK, PAPER, SCISSORS GAME ===")
print("Type 'quit' anytime to finish the game.\n")

while True:
    computer_choice = random.choice(choices)
    user_choice = input("Enter Choice (rock / paper / scissors): ").lower()
    
    if user_choice == "quit":
        print(f"\nFinal Score -> You: {user_score} | Computer: {comp_score}")
        break
        
    if user_choice not in choices:
        print("[!] Invalid input. Try again.")
        continue
        
    print(f"Computer chose: {computer_choice}")
    
    # Game Logic Check
    if user_choice == computer_choice:
        print("-> It's a TIE!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        print("-> You WIN this round! 🎉")
        user_score += 1
    else:
        print("-> Computer WINS this round! 🤖")
        comp_score += 1
        
    print(f"Scoreboard -> You: {user_score} | Computer: {comp_score}\n" + "-"*30)
