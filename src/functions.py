import data

def drawMap():
    print("The Dungeon Map:")
    print(" ")
    for y in range(len(data.cells)):
        for x in range(len(data.cells[y])):
            if data.cells[y][x] == 1:
                p = "W"
            else:
                p = "E"
            
            if x == data.playerX and y == data.playerY:
                p = "P"
                
            print(p, end=" ")
        print("")
    print(" ")
