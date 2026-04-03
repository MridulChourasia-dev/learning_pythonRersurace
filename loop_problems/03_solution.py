# print the multiplicaition table for a given numbers up to 10 but skip the fifth iteration 

numbers = 3
for i in range(1,11):
    if i == 5:
        continue
    print(numbers, "x", i, "=", numbers * i)
