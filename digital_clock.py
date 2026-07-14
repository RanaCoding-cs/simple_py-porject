import time
import os
import pyfiglet
from colorama import Fore

while True:
    os.system("clear")
    font = pyfiglet.figlet_format('RanaCoding-cs')
    print(font)
    current_time = time.strftime("%I:%M:%S %p")
    print(f"===Digital Clock===\n  {current_time}")
    time.sleep(1)

