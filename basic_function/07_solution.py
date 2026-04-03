# Write a function that takes variable number of arguments 
# and return thir sum

def sum_all(*args):
    print(args)
    for i in args:
        print(i * 2)
    return sum(args)

print(sum_all(1,2,3))