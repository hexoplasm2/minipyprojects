import random

# A game of battleships

p1grid = [[random.random() < 0.2 for j in range(10)] for i in range(10)]

print(p1grid)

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
col = int(choice[0])-1
row = int(ord(choice[1].lower())-97)
if p1grid[row][col] == True:
    print("Hit!")
else:
    print("Miss!")