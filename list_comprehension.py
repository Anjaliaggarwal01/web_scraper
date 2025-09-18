"""List comprehension = a concise way to create lists
in python. Compact and easier to read than traditional loops
[expression for singularvalue in iterable if condition]"""

#traditional

doubles = [] #empty list or array
for x in range(1, 11): #second argument is exculsive
    doubles.append(x * 2)

print(doubles)

    #loop rewritten as list comprehension
doubles = [x * 2 for x in range(1, 11)]

print(doubles)