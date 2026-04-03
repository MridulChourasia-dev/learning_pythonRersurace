# Movie ticket are priced based on age: 12$ for adults(18 and over ), $8 for children , everyone gets a $2 discount on wednesday.

age = 22

day="wedensday"
price = 12 if age >= 18 else 8
if day == "wedensday":
    price -= 2
    
print("Ticktet price for you is &", price)