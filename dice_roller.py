import random
import time

def dice_roller():
    sides = int(input(f"This is the Dice Roller Game! Choose your Dice by choosing a number:"))
    time.sleep(2)
    print("""Rolling the Dice with the specified number of sides...""")
    time.sleep(3)
    print(" * SUSPENSE DRUM ROLLING * ")
    time.sleep(4)
    print(f"Your number is... {random.randint(1, sides)}")
    #print(random.random())


dice_roller()
