def validate_age(age):
    if age < 0 or age > 120:
        raise ValueError("Age must be between 0 and 120.")
    
try: 
    user_age = int(input("Enter your age: "))
# validate_age will be called to check if the age is valid. If not, it will raise a ValueError.
    validate_age(user_age)
    print(f"Your age is: {user_age}")
# except block to catch the ValueError raised by validate_age and print the error message.    
except ValueError as e:
    print(f"Invalid: {e}")