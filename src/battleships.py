import random, subprocess

# A game of battleships

def populateGrid(length):
    if not(11 > length > 0):
        print("Invalid")
        return

    while True:
        x = random.randint(0,9)
        y = random.randint(0,9)
        x2,y2 = x,y
        z = length-1


        rotation = random.randint(1,4)

        if rotation == 1:
            y-=z
        elif rotation == 2:
            x+=z
        elif rotation == 3:
            y+=z
        else:
            x-=z
        
        # Checks if it is valid
        if 10>x>=0 and 10>y>=0:
            if y == y2:
                cells = [(y,i) for i in range(min(x,x2),max(x,x2)+1)]
                    
            else:
                cells = [(i,x) for i in range(min(y,y2),max(y,y2)+1)]
                

            if not any(grid[a][b] for a,b in cells):
                for a,b in cells:
                    grid[a][b] = True
                break

def seeGrid():
    print("  1 2 3 4 5 6 7 8 9 10")
    for k,v in enumerate(sightgrid):
        row = " ".join(v)
        print(chr(k+ord("A")),row)

def clear():
    subprocess.run(["clear"], check=True)

grid = [[False for _ in range(10)] for _ in range(10)]
populateGrid(2)
populateGrid(3)
populateGrid(3)
populateGrid(4)
populateGrid(5)
sightgrid = [["□" for _ in range(10)] for _ in range(10)]

clear()
print("Welcome to Batteships!\n\nEnter a grid code to attack a certain square.")
print("If there is a ship there, it will be marked with an X, and an • if you miss.")
print("\nYou have to take down:\nDestroyer (2)\nSubmarine (3)\nCruiser (3)\nBattleship (4)\nAircraft carrier (5)")
proceed = input("\nNow that you know how to play, press Enter to continue. ")
while True:
    clear()

    if sum(row.count("X") for row in sightgrid) == 17:
        print("You win!")
        break
    seeGrid()
    x = input("Enter a grid code (e.g. 10-A): ")
    while True:
        try:
            parse = x.split("-")
            row = int(parse[0])-1
            col = int(ord(parse[1].upper()))-ord("A")
            if grid[col][row] == True:
                sightgrid[col][row] = "X"
                break
            else:
                sightgrid[col][row] = "•"
                break
        except:
            print("Invalid, try again")
            inp = input("Enter a grid code (e.g. 10-A): ")
