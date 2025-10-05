print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
direction=input("You are travelling and come across a crossroad would you like to go left or right ").lower()
if direction=="right":
    print("oh no! You have jumped into a chasm, you did not survive ")
if direction=="left":
    river=input("You are now faced with a river would you like to swim across it or wait for a boat ").lower()
    if river=="wait":
        print("You have reached the treasure room successfully ")
        door = input(
            "You are now faced with three doors red,yellow and blue which door would you like to enter? choose wisely! ").lower()
        if door == "red":
            print("Oh no! Snakes were kept here as a trap, you did not survive ")
        elif door=="blue":
            print("Oh no! This room was a poison chamber you did not survive ")
        else:
            print("You have now moved on to the final challenge")
            print("There is a small room in front of you protected by a dragon to unlock it safely you must solve 3 questions, the answers to these questions gives to the digits of the 6 digit pin if attempted wrong consequences must be faced")
            one=(input("What is 35 times 5 divided into 7 parts "))
            two= (input("What is remainder when you divide 80 by 60 "))
            three=(input("What is sum of the answers of the above two questions "))
            ans= one+two+three
            if ans== "252045":
                print("You have found the treasure")
            else:
                print("You were killed by the dragon")

    else:
        print("Oh no! There were alligators in the river you did not survive")