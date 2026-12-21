import functions
import data
import os

def checkInput():
    os.system("clear")

    functions.drawMap()

    print("Choose your action:")
    print("1. Move")
    print("2. Check Inventory")
    choice = input("> ")

    if choice == "1":
        MoveTurn()
        
            


def MoveTurn():
    os.system("clear")

    functions.drawMap()

    print("You chose to move. but where to?")
    print("1. Left")
    print("2. Up")
    print("3. Right")
    print("4. Down")
    print("0. Return...")

    choice = input("> ")

    if choice == "1":
        Move("1")
    elif choice == "2":
        Move("2")
    elif choice == "3":
        Move("3")
    elif choice == "4":
        Move("4")
    elif choice == "0":
        turn()
    else:
        os.system("clear")
        print("Please choose existing item...")
        input("> ")
        MoveTurn()


def turn():
    functions.drawMap()
    checkInput()


def Move(i):
    if i == "1":
        data.playerX