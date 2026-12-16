''' FUNCTIONS
    (1) DEFINE VS CALL
    (2) Parametr vs Argument
    (3) Keyword & deafult arguments 
    (4) Scope
'''

print("===== DEFINE vs CALL =====")

# build in function > print() type ()
# Function - reusable block of code! "mantiqni ishga tushuruvchi kodblock"
# Instead od block {} in JAVA,  Python uses indentation

# DEFINE


def greet(a):
    print(f"How do you do, {a}")


def greeting(b):
    print("greeting is execured")
    return f"hi {b}"


# CALL - execute
result1 = greet("DAVID")
print("result1:", result1)


result2 = greeting("JUSTIN")
print("result2:", result2)


print("====== Keyword & Default arguments =====")


# DEFINE
def give_greet(name, age=99):
    print("give_greet is executed")
    return f" Hi {name}, you are {age} years old"


# CALL
result3 = give_greet(name="DAVIDDD", age=23)  # keyword argument
print("result3:", result3)


result4 = give_greet(name="DAVIDDD",)  # default argument
print("result4:", result4)


print("====== SCOPE priority======")

b = 100  # 3


def calculate(a, b):  # 2
    c = a * b  # 1
    print(f"the c value: {c}")


# CALL
calculate(5, 10)
