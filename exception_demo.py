def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."
    except TypeError:
        return "Error: Both inputs must be numbers."
    else:
        return result
a = float(input("Enter a number for A: "))
b = float(input("Enter a number for B: "))
result = safe_divide(a, b)
print(f"The result of dividing {a} by {b} is: {result}")
