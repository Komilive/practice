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


print(" ===== Error handling system ===== ")
car_dict = dict(name="TRAX", year=2024, electric=True)

try:
    print("passed here")
    a = car_dict. speed
    result = car_dict["origin"]
    print("result:", result)
except KeyError as err:
    print("No origin state property found:", err)
except AttributeError as err:
 # except Exception as err: bu har qanday errorlarni handling qilishga yordam beradi

    print("No speed found:", err)
else:
    print("Executed successfully without errors")
finally:
    print("Final closing logic")
