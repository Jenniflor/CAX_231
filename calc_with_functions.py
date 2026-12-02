#Creating a calculator with functions
#Defining the functions for each operation
def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a,b):
    return a * b

def divide(a,b):
    if b == 0:
        raise ValueError("Denominator cannot be zero.") #No division by zero
    return a / b
#Defining a function to perform the calculation based on user input
def calculate(a, b, op):
     if op == "+":
         print(add(a, b))
     elif op == "-":
        print(subtract(a, b))
     elif op == "*":
         print(multiply(a, b))
     elif op == "/":
         print(divide(a, b))
     else: 
         print("Invalid operation symbol. Please select from +, -, *, /.")
try:
    a = float(input("Enter a number for A: "))
    op = input("Enter the operation symbol (+, -, *, /): ")
    b = float(input("Enter a number for B: "))

    calculate(a, b, op) 
except ValueError as e:
    print(f"Error: {e}")