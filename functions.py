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
