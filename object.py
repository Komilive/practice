'''OBJECTS
    (1) What is object
    (2) Iterable objects & RANGE
    (3) DICTIONARY
    (4) Error handling system
'''

import array  # package/module
import math  # package
from math import ceil


print("========= What is Object ========")

# An object has state and method properties
# Everything is object in Python!

print(type('Hello World'))
print(type(100))
print(type(True))
print(type(array))
print(type(math))

# Paradigms > Functional Programming & OOP
# OOP has 4 CONCEPTS > Abstruction , Encapsulation, Inheritence, Polymorphism

result1 = math.ceil(11.9)
print("result1:", result1)

result2 = math.ceil(19.8)
print("result2:", result2)
