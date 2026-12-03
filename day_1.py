
# Open the saved input file from Advent of Code
with open('advent_of_code_1_input.txt', 'r') as file:
    input = file.read().splitlines()
    
def productCommonThree(input: list)->int:
    dict = {}
    for num in input:
        # Adds number to the dictionary if not yet in the dictionary, and sets the occurrence to 1.
        # Otherwise increments occurrence.
        if num not in dict:
            dict[num] = 1
        else:
            dict[num]+=1
    # Sorts the dictionary by highest occurrence (The key is the number, the item is the number of occurrences),
    # and saves it into a list reverse = True sorts in descending order.
    sortedList = sorted(dict.items(), key = lambda item: item[1], reverse = True)
    # Extracts the first three keys from the sorted list, and saves them as integers into a new list.
    topThree = [int(num[0]) for num in sortedList[:3]]
    # Calculates the product of the top three most commonly occurring numbers and returns it
    product = topThree[0] * topThree[1] * topThree[2]
    return product
       
finalProduct = productCommonThree(input)
print(finalProduct)