#           OVERLOADING using default arguments

def add(a, b, c=None):
    if c is None:
        print("You passed a & B")
        return a + b
    else:
        print("You passed a, b & C")
        return a + b + c


print( add(5,6) )

print( add(5,6, 0) )