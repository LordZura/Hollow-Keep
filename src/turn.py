import functions
import data
import os
import sys
import tty
import termios
import random


def inventory():
    print(data.inventory)

def enemyLogic():
    for enemy in data.enemies:
        x = enemy[1]
        y = enemy[2]

        newX = x
        newY = y

        if x < data.playerX:
            newX = x + 1
        elif x > data.playerX:
            newX = x - 1
        elif y < data.playerY:
            newY = y + 1
        elif y > data.playerY:
            newY = y - 1

        if data.cells[newY][newX] != "w":
            enemy[1] = newX
            enemy[2] = newY


def turn():
    message = ""

    while True:
        os.system("clear")

        setSurroundings()
        functions.drawMap()

        print("WASD to move | I to open inventory | Q to quit")

        if message:
            print(message)

        choice = getKey()

        if choice == "a":
            moved = Move("1")
        elif choice == "w":
            moved = Move("2")
        elif choice == "d":
            moved = Move("3")
        elif choice == "s":
            moved = Move("4")
        elif choice == "i":
            inventory()
            input("> ")
            continue
        elif choice == "q":
            break
        else:
            continue

        if moved == False:
            message = "You can't move there!"
        else:
            message = ""
            enemyLogic()

def openLoot():
    randomLoot = random.randint(0, len(data.possibleLoot) - 1)

    data.inventory.append(data.possibleLoot[randomLoot])


def revertItem(x, y):
    data.cells[y][x] = "e"


def checkSurroundings(i):
    global x, y

    if i == "1":
        nextCell = data.surroundings[1][0]
        x = data.playerX - 1
        y = data.playerY
    elif i == "2":
        nextCell = data.surroundings[0][1]
        x = data.playerX
        y = data.playerY - 1
    elif i == "3":
        nextCell = data.surroundings[1][2]
        x = data.playerX + 1
        y = data.playerY
    elif i == "4":
        nextCell = data.surroundings[2][1]
        x = data.playerX
        y = data.playerY + 1
    else:
        return False

    if nextCell == "w":
        print("You can't move there. There's a wall!")
        input("> ")
        return False
    elif nextCell == "i":
        print("You have found loot! open it?")
        print("1. yes")
        print("2. no..?")
        choice = input(">")
        if choice == "1":
            openLoot()
            revertItem(x, y)
        elif choice == "2":
            print("huh... no?")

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
        return False

    if i == "1":
        data.playerX -= 1
    elif i == "2":
        data.playerY -= 1
    elif i == "3":
        data.playerX += 1
    elif i == "4":
        data.playerY += 1

    return True

def getKey():
    oldSettings = termios.tcgetattr(sys.stdin)

    try:
        tty.setcbreak(sys.stdin.fileno())
        key = sys.stdin.read(1)
    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, oldSettings)

    return key.lower()