import time
import random
#we set our options
tools = "rock","paper","scissors"

#we run the game into a bucle
while True:
    #let's make the moves ;)
        machine = random.choice(tools)
        player_move = str(input("JAN... KEN... PON!! LET'S PLAY A GAME! Choose, rock, paper or scissors:").lower().strip())
        
        #structure
        time.sleep(1)
        if player_move in tools:
            try:
                if player_move == machine:
                    print("AIKO DESHO!!")
                elif (player_move == "rock" and machine == "paper") or (player_move == "paper" and machine == "rock"):
                    print("paper wins!!")
                elif (player_move == "scissors" and machine == "rock") or (player_move == "rock" and machine == "scissors"):
                    print("rock wins!!")
                elif (player_move == "scissors" and machine == "paper") or (player_move == "paper" and machine == "scissors"):
                    print("scissors wins!!")  
            finally:
                time.sleep(1)
                print("THAT WAS FUN! LET'S PLAY AGAIN ;)")
                time.sleep(1)
        else:
            time.sleep(1)
            print("That ain't an option pal")
            time.sleep(1)
            print("THAT WAS FUN! LET'S PLAY AGAIN ;)")
            time.sleep(1)
            
