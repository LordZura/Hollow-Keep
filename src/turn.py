import functions
import data

def checkInput():
    choice = input("> ")

    if choice == "1":
        print("You chose to move. but where to?")
        print("1. Left")
        print("2. Up")
        print("3. Right")
        print("4. Down")
        print("0. Return...")


def turn():
    functions.drawMap()
    checkInput()


