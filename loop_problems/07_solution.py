# keep asking the user for input until they enter a number between 1 to 10

while True:
   number = int(input("Enter the value B/W 1 to 10: "))
   if 1 <= number <= 10:
       print("thanks")
       break
   else:
       print("Invalid number try Again ")
       