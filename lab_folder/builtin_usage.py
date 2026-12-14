import math as mt
import random as rad
import platform as plt

randNum = rad.randint(1, 100) #Generating random integer between 1 to 100 inclusive
print(f"Random number between 1 and 100: {randNum}")

sqrtNum = mt.sqrt(randNum) #Calculating square root of the random number
floored_sqrtNum = mt.floor(sqrtNum) #Flooring the square root value
print(f"Floored square root of {randNum}: {floored_sqrtNum}")

os_name = plt.system() #Getting the name of the operating system
print(f"Operating System: {os_name}")

py_version = plt.python_version() #Getting the version of Python
print(f"Python Version: {py_version}")