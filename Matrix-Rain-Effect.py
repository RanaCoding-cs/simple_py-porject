import random
import time
import os

# Clear the screen first
os.system('clear')

print("--- PRESS CTRL+C TO STOP THE MATRIX ---")
time.sleep(2)

# Dynamic characters to drop (Numbers and symbols)
matrix_chars = ["0", "1", " ", " ", "$", "%", "#", "@", "&"]

try:
    while True:
        # Generate a random line of characters spread out across the terminal width
        line = "".join(random.choice(matrix_chars) for _ in range(35))
        print(line)
        # Control the speed of the falling effect
        time.sleep(0.05)
except KeyboardInterrupt:
    print("\n[!] Matrix effect stopped.")
