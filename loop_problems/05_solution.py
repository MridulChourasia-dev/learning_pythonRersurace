# Given a strnig, find a frist non-repeated character,
input_str = "teeteracdadc"

for char in input_str:
   if input_str.count(char) == 1:
        print("Char is: ", char)
        break