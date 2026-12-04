import random

# A game of battleships

p1grid = [[bool(random.getrandbits(1))]*10 for i in range(10)]

def seeGrid():
    for x in p1grid:
        for y in x:
            if y == True:
                print("■",end=" ")
            else:
                print("□",end=" ")
        print()

seeGrid()


choice = input("Enter a grid code: ")
pos1 = int(choice[0])-1
pos2 = int(ord(choice[1].lower())-97)
if p1grid[pos1][pos2] == True:
    print("Hit!")
else:
    print("Miss!")