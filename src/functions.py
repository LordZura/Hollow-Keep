import data

def drawMap():
    print("The Dungeon Map:")
    print(" ")
    for y in range(len(data.cells)):
        for x in range(len(data.cells[y])):
            if data.cells[y][x] == "w":
                p = "W"
            elif data.cells[y][x] == "e":
                p = "E"
            else:
                p = "U"
            
            if x == data.playerX and y == data.playerY:
                p = "P"
                
            print(p, end=" ")
        print("")
    print(" ")
