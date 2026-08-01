# Executes a line of code for a specified number of times


# for x in  reversed(range(1, 11)):
#    print(x)
# print("Happy new year!")

# credit_card = "1234-1234-1234-1234" # only strings

# for x in credit_card:
#    print(x)

for x in range(1, 21): # skipping a number
    if x == 13:
        continue
    else:
        print(x)

for x in range(1, 21): # count only till that number
    if x == 13:
        break
    else:
        print(x)
