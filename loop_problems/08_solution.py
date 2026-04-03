# Check the number is prime or not

number = 29 
is_prime = True

if number > 1:
    for i in range(2, number):
        if (number % i) == 0:
            is_prime = False
            break
        
print("The number is Prime: ", is_prime)