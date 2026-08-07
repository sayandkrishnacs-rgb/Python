#2d collections are lists within lists
fruits =     ["apple", "banana", "orange"]
vegetables = ["carrot", "broccoli", "spinach"]
meats =      ["chicken", "beef", "pork"]

# Create a 2D list containing all the lists
food = [fruits, vegetables, meats]

#print(food) 
#print(food[0][0]) # [row],[column]
#print(food[1][0]) # [row],[column]
#print(food[2][0]) # [row],[column]
#print(food[2][2]) # [row],[column]
  
#for collection in food:
#    for item in collection:
#        print(item, end=" ") #

# create a 2d keypad in phone...

keypad = [
    ["1", "2", "3"],
    ["4", "5", "6"],
    ["7", "8", "9"],
    ["*", "0", "#"]
]

for row in keypad:
    for number in row:
        print(number, end=" ")
    print()

