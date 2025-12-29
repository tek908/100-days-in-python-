def power_raiser(n):
    return lambda x:x**n 
square = power_raiser(2)
cube = power_raiser(3)
print(square(5))
print(cube(2))
