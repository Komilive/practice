'''CLASS
(1) What is class
(2) ordinary vs static properties
(3) special methods
'''

print(" ===== What is class ===== ")
# class - blueprint for object creation!
# structure > state constructor method


class Person():
    # state
    message = "class state property"

    # constructor

    def __init__(self, name, age):
        self.name = name
        self.age = age

    # method

    def introduction(self):
        print(f"{self.name} says How do you do!")

    def say_age(self):
        print(f"{self.name} says I am {self.age}!")

    @classmethod
    def explain(cls):
        print("static method property executed!")


person1 = Person("David", 23)

# Ordinary state
print("person1.name:", person1.name)

# Ordinary method

person1.introduction()
person1.say_age()

# static state
new_messages = Person.message
print("new_message:", new_messages)

# static method
Person.explain()
