# nested loops...loop within a loop..

# for y in range(3):
  #  for x in range(1,10):
  #     print(x,end="")
  #  print()  # Print a newline after each row


rows = int(input("enter the number of rows: "))
columns = int(input("Enter the number of columns: "))
symbol = input("Enter the symbol to be used:  ")

for y in range(rows):
    for x in range(columns):
        print(symbol,end="")
    print()