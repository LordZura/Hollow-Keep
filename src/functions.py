import data


def drawMap():
    print("The Dungeon Map:\n")

    for y in range(len(data.cells)):
        for x in range(len(data.cells[y])):
            hasEnemy = False
            for enemy in data.enemies:
                if enemy[1] == x and enemy[2] == y:
                    hasEnemy = True
                    break

            if x == data.playerX and y == data.playerY:
                tile = "\033[92m P \033[0m"
            elif hasEnemy:
                tile = "\033[91m E \033[0m"
            elif data.cells[y][x] == "w":
                tile = "\033[90m███\033[0m"
            elif data.cells[y][x] == "e":
                tile = "\033[37m · \033[0m"
            elif data.cells[y][x] == "d":
                tile = "\033[93m D \033[0m"
            elif data.cells[y][x] == "i":
                tile = "\033[37m o \033[0m"
            else:
                tile = "U"

            print(tile, end="")

        print()

    print()
