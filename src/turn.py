from types import BuiltinMethodType
from typing import clear_overloads
import functions
import data
import os
import sys
import tty
import termios
import random


def inventory():
    print(data.inventory)


def enemyLogic(condition):
    if condition:
        pDamage = data.playerStats['damage'] + data.equippedWeaponDamage
        pHealth = data.playerStats['health']

        for enemy in data.enemies:
            if enemy[1] == x and enemy[2] == y:
                enemy[0] -= pDamage

                print("You attacked the enemy for", pDamage, "damage!")
                print("Enemy health:", enemy[0])

                if enemy[0] <= 0:
                    print("You defeated the enemy!")
                    data.enemies.remove(enemy)
                    input("> ")
                    return True

                enemyDamage = 5
                pHealth -= enemyDamage

                data.playerStats['health'] = pHealth

                print("The enemy attacked you for", enemyDamage, "damage!")
                print("Your health:", pHealth)

                input("> ")
                return False

    else:
        print("You decided to leave the enemy alone.")
        input("> ")
        return False

    return False


def turn():
    message = ""

    while True:
        os.system("clear")

        setSurroundings()
        functions.drawMap()

        print("WASD to move | I to open inventory | Q to quit")
        print("Health:", data.playerStats['health'])
        print("Damage:", data.playerStats['damage'] + data.equippedWeaponDamage)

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

        if data.playerStats['health'] <= 0:
            os.system("clear")
            print("You have been defeated!")
            input("> ")
            break

        if moved == False:
            message = "You can't move there!"
        else:
            message = ""


def openLoot():
    randomLoot = random.randint(0, len(data.possibleLoot) - 1)

    loot = data.possibleLoot[randomLoot]

    data.inventory.append(loot)

    print("You found", loot[0], "with", loot[1], "damage!")

    if loot[1] > data.equippedWeaponDamage:
        data.equippedWeaponDamage = loot[1]
        print("You equipped it!")
    else:
        print("Your current weapon is stronger.")

    input("> ")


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
        choice = input("> ")

        if choice == "1":
            openLoot()
            revertItem(x, y)
        elif choice == "2":
            print("huh... no?")

    else:
        hasEnemy = False

        for enemy in data.enemies:
            if enemy[1] == x and enemy[2] == y:
                hasEnemy = True
                break

        if hasEnemy:
            print("You have encountered an Enemy! Attack it?")
            print("1. yes")
            print("2. no")
            choice = input("> ")

            if choice == "1":
                return enemyLogic(True)
            elif choice == "2":
                return enemyLogic(False)
            else:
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