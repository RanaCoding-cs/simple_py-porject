import random

# ASCII faces of the dice from 1 to 6
dice_faces = {
    1: [" ----- ", "|     |", "|  *  |", "|     |", " ----- "],
    2: [" ----- ", "|*    |", "|     |", "|    *|", " ----- "],
    3: [" ----- ", "|*    |", "|  *  |", "|    *|", " ----- "],
    4: [" ----- ", "|*   *|", "|     |", "|*   *|", " ----- "],
    5: [" ----- ", "|*   *|", "|  *  |", "|*   *|", " ----- "],
    6: [" ----- ", "|*   *|", "|*   *|", "|*   *|", " ----- "]
}

print("=" * 35)
print("     TERMINAL DICE SIMULATOR     ")
print("=" * 35)

while True:
    user_input = input("\nPress [ENTER] to roll the dice (or type 'q' to quit): ").lower()
    if user_input == 'q':
        print("Thanks for playing!")
        break
        
    roll = random.randint(1, 6)
    print(f"\nYou rolled a {roll}!\n")
    
    # Print the ASCII face line by line
    for line in dice_faces[roll]:
        print("      " + line)
