import random

# A game of battleships

p1grid = [[False for _ in range(10)] for _ in range(10)]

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
                

            if not any(p1grid[a][b] for a,b in cells):
                for a,b in cells:
                    p1grid[a][b] = True
                break
            
        




def seeGrid():
    for x in p1grid:
        for y in x:
            if y:
                print("■",end=" ")
            else:
                print("□",end=" ")
        print()

populateGrid(2)
populateGrid(3)
populateGrid(3)
populateGrid(4)
populateGrid(5)
seeGrid()

choice = input("Enter a grid code: ")
col = int(choice[0])-1
row = int(ord(choice[1].lower())-97)
if p1grid[row][col] == True:
    print("Hit!")
else:
    print("Miss!")
