from colorama import Fore
import pyfiglet
import requests
import os
import sys
import time
import time
import os

'''def clear_screen():
    clear_screen()'''
    
'''def show_banner():
    font = pyfiglet.figlet_format('SR IMRAN')
    print(font)'''

'''while True:
    os.system("clear")
    current_time = time.strftime("%H:%M:%S%P")
    print(f"===Digital Clock===\n   {current_time}")
    time.sleep(1)
    '''
while True:
    os.system("clear")
    font = pyfiglet.figlet_format('SR IMRAN')
    print(font)
    # %I দিয়ে ১২ ঘণ্টার ফরম্যাট এবং %p দিয়ে AM/PM দেখানো হয়
    current_time = time.strftime("%I:%M:%S %p")
    print(f"===Digital Clock===\n   {current_time}")
    time.sleep(1)
