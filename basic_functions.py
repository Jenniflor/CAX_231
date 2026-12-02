
# defined function to greet users by their name
def greet_user(name):
    print("Hi", name , "Welcome!")

name = input("Hi! \n What's your name? ")
greet_user(name)

#defined function that calculates the sum of both variable numbers    
def add_two_numbers(a,b):
    print(a + b)
a= float(input("Enter a number for A: "))
b= float(input("Enter a number for B: "))
#calling the function to print the result
add_two_numbers(a,b)

def is_even(num):
    return num % 2 == 0 

for _ in range (2): 
    num = int(input("Enter a number: "))
    print(f"{num} is even: {is_even(num)}")