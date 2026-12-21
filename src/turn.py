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
        
    if choice == "test":
        print(data.surroundings[2][1])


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
    setSurroundings()
    checkInput()

def checkSurroundings(i):
    if i == "1":
        nextCell = data.surroundings[1][0]
    elif i == "2":
        nextCell = data.surroundings[0][1]
    elif i == "3":
        nextCell = data.surroundings[1][2]
    elif i == "4":
        nextCell = data.surroundings[2][1]
    else:
        return False

    if nextCell == "w":
        print("You can't move there. There's a wall!")
        input("> ")
        return False

    return True

def setSurroundings():
    left = data.playerX - 1
    right = data.playerX + 1
    up = data.playerY - 1
    down = data.playerY + 1

    data.surroundings = [
        [data.cells[up][left], data.cells[up][data.playerX], data.cells[up][right]],
        [data.cells[data.playerY][left], "p", data.cells[data.playerY][right]],
        [data.cells[down][left], data.cells[down][data.playerX], data.cells[down][right]]
    ]

def Move(i):
    setSurroundings()

    if checkSurroundings(i) == False:
        turn()
        return

    if i == "1":
        data.playerX -= 1
    elif i == "2":
        data.playerY -= 1
    elif i == "3":
        data.playerX += 1
    elif i == "4":
        data.playerY += 1

    setSurroundings()

    turn()