#           OVERLOADING using variable number of arguments

def sum(*args):
    total = 0
    for arg in args:
        total += arg
    return total

print(sum(1))
print(sum(1, 2))
print(sum(1, 2, 3))
print(sum(1, 2, 3, 4, 5, 6, 7, 8, 9, 10))