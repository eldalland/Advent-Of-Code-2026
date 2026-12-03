
# Open the saved input file from Advent of Code
with open('advent_of_code_1_input.txt', 'r') as file:
    input = file.read().splitlines()
    
def productLeastCommonThree(input: list)->int:
    dict = {}
    for num in input:
        # Adds number to the dictionary if not yet in the dictionary, and sets the occurrence to 1.
        # Otherwise increments occurrence.
        if num not in dict:
            dict[num] = 1
        else:
            dict[num]+=1
    # Sorts the dictionary by lowest occurrence (The key is the number, the item is the number of occurrences),
    # and saves it into a list. This time I am ommiting reverse, to sort in ascending order.
    sortedList = sorted(dict.items(), key = lambda item: item[1])
    # Extracts the first three keys from the sorted list, and saves them as integers into a new list.
    bottomThree = [int(num[0]) for num in sortedList[:3]]
    # Calculates the product of the three least commonly occurring numbers and returns it
    product = bottomThree[0] * bottomThree[1] * bottomThree[2]
    return product
       
finalProduct = productLeastCommonThree(input)
print(finalProduct)