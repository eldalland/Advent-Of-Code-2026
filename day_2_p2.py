from day_2 import *
# Dictionary to tally how many moves for each color are in the program text.
colorOccurences = {
    'r' : 0,
    'o' : 0,
    'y' : 0,
    'g' : 0,
    'b' : 0,
    'v' : 0,
}

def calcLongestDistance(input: list) -> list:
    # Puzzle states the the sequence starts with red or 'r'.
    longestDistance = ['r']
    for i in range (len(input)):
        color = longestDistance[i]
        maxDistance = 6
        colorFound = False
        colorToAdd = ""
        # This returns the color that will cause the robot to travel the greatest distance as its next step.
        # If the calculated color has no more moves left, calculates the color for the next best distance.
        while not colorFound:
            foundColor = nextFarthestColor(color,maxDistance)
            if colorOccurences[foundColor] > 0:
                colorToAdd = foundColor
                colorOccurences[foundColor] -=1
                colorFound = True
            else:
                maxDistance -= 1
        longestDistance.append(colorToAdd)
    return longestDistance
# Calculates the distance between two colors, and checks to see if it matches given distance.        
def nextFarthestColor(inputColor: str, steps: int) -> str:
    for color in colorDict:
        if calcDistance([inputColor,color]) == steps:
            return color
# Tallies occurences of each color from input text into dictionary.
for color in input:
    if color in colorOccurences:
        colorOccurences[color] += 1
longestList = calcLongestDistance(input)
longestDist = calcDistance(longestList)
print(longestDist)