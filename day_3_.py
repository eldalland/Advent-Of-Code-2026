with open('advent_of_code_3_input.txt', 'r') as file:
    input = [ln.rstrip() for ln in file.readlines()]

test = [
    ['.', '#', '#', '#', '.',],
    ['#', '.', '.', '.', '#',],
    ['#', '.', '.', '.', '#',],
    ['#', '.', '.', '.', '#',],
    ['.', '#', '#', '#', '.',],
]
test2 = [
    ['#', '.', '#', '#', '#'],
    ['.', '#', '#', '.', '#'],
    ['#', '#', '.', '#', '#'],
    ['.', '#', '.', '#', '.'],
    ['.', '#', '#', '.', '#']
]

trees = [[x, y] for x, row in enumerate(
    input) for y, char in enumerate(row) if char == '#']

numSquares = 0
# Formulas for finding opposite corners of a square given one side
# opp trees[i] = (x2 + cy,y2 - cx)
# opp trees[j] = (x1 + cy,y1 - cx)
for i in range(len(trees)):
    for j in range(i+1, len(trees)):
        x1, x2 = trees[i][0], trees[j][0]
        y1, y2 = trees[i][1], trees[j][1]
        cx, cy = x1-x2, y1-y2
        # Checks if opposite corners are present within the input
        # incremenets numSquares if found
        if [x2+cy, y2-cx] in trees and [x1+cy, y1-cx] in trees:

            numSquares += 1

# Accounts for duplicate squares found.
print(numSquares//2)
