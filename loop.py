name = input("enter your name: ")

#if name == "":
#    print("you did not enter a name")
#else:
#    print(f"hello, {name}")

while name == "":
    print("you did not enter a name")
    name = input("enter your name: ")
print(f"hello,{name}")

age = int(input("Enter your age: "))

while age<0:
    print("you did not enter a valid age")
    age = int(input("Enter your age: "))

print(f"you are {age} years old")

num = int(input("enter a number: "))

while num<1 or num>10:
    print(f"the {num} is not valid")
    num = int(input("Enter a number: "))

print(f"you number is {num}")
