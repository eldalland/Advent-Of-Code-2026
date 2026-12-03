# Open the saved input file from Advent of Code.
with open('advent_of_code_2_input.txt', 'r') as file:
    text = file.read()
# Creates a list of all the characters in the input text. 
input = list(text)
# Remove \n from the end.
input.pop()
# Assigning numerical values to colors to create a sequence.
colorDict = {
    'r' : 1,
    'o' : 2,
    'y' : 3,
    'g' : 4,
    'b' : 5,
    'v' : 6,
}

def calcDistance(input: list) -> int:
    distance = 0
    for i in range(1,len(input)):
        color = input[i]
        prevColor = input[i-1]
        # Special case for repeated colors, same color = 1 full sequence away.
        if color == prevColor:
            distance += 6
        # Special case for when the next color is in the next sequence, 
        # How many steps to complete the current sequence + steps in new sequence to reach next color.
        elif colorDict[color] < colorDict[prevColor]:
            distance += 6 - colorDict[prevColor] + colorDict[color] 
        else:
            distance += colorDict[color] - colorDict[prevColor]
    return distance
# The puzzle states that the robot always starts from red or 'r'.
distance = calcDistance(['r'] + input)
print(distance)