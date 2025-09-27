import random
import time
def number_guesser():
    number = int(input(f"Time to guess your number!!! Write down your number and i'll guess it ;):"))
    guess = random.randint(1,number)
    time.sleep(2)
    print(" * DRUM ROLLING SUSPENSE * ")
    time.sleep(3)
    print(f"Your number is... {guess}!!")
    time.sleep(1)
    print("Did i got it? ;)")
    
    
number_guesser()