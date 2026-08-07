# dictionaries  = collection of {key:value} pairs
# ordered and changable . no duplicates allowed

capitals = {"USA": "Washington, D.C.", 
            "France": "Paris", 
            "Germany": "Berlin"}

#print(dir(capitals)) # shows all the methods available for dictionaries
#print(help(capitals)) # shows all the methods available for dictionarie
 
print(capitals.get("USA")) # gets the value for the key "USA"
print(capitals.get("France")) # gets the value for the key "France"

print(capitals.get("Germany")) # gets the value for the key "Germany"

print(capitals.get("Italy")) # gets the value for the key "Italy" (returns None if key not found)
if capitals.get("Italy"):
       print("That capital exists!")
else:
       print("That capital does not exist!")

# used to check if a key exists in the dictionary
if "USA" in capitals:
    print("That capital exists!")   

capitals.update({"Italy": "Rome"})

print(capitals)

capitals.update({"USA": "Detriot"})  # updates the value for the key "USA" to "Detriot"
print(capitals)

capitals.pop("Germany") # removes the key "Germany" and its value from the dictionary
print(capitals)

#capitals.clear() # removes all items from the dictionary
#print(capitals) 

capitals.popitem() # removes the last inserted item from the dictionary
print(capitals) 

keys = capitals.keys() # returns a view object that displays a list of all the keys in the dictionary
print(keys)


for key in capitals:
    print(key) # prints all the keys in the dictionary

values = capitals.values() # returns a view object that displays a list of all the values in the dictionary
print(values)

for value in capitals.values():

   print(value) # prints all the values in the dictionary

items = capitals.items() # returns a view object that displays a list of all the key-value pairs in the dictionary
print(items)