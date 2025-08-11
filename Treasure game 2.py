                                            #Treasure game
import random
print ("Welcomr to the treasure game")
start = input ("Press Enter to continue \n")
if start != "":
    exit()
treasure_map = [
    ['⭕', '⭕', '⭕', '⭕'],
    ['⭕', '⭕', '⭕', '⭕']
    ]  
print (f"now you see the map \n{treasure_map[0]} \n{treasure_map[1]}")                                         
random_row = random.randint(0,1) 
random_column = random.randint(0,3)
treasure_place = (random_row,random_column)
valid_answers = ['11','12','13','14','21','22','23','24']
player_choice = input (" select a row and a column \n")
if player_choice not in valid_answers:
    print ("Your answer is out of the range or invalid")
    exit()
player_row =int(player_choice[0])-1
player_column =int(player_choice[1])-1
player_result = (player_row,player_column)
if player_result == treasure_place:
    print("Congrats 🎉🎊🍾, you found the treasure 🪙🪙🪙")
else:
        print("Good luck next time 🙂🙂")
