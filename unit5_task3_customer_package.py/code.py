# Custom Package Example

# Create package folder: mypackage
# Inside mypackage, create __init__.py

# File: mypackage/calculator.py

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b


# Main Program

from mypackage import calculator

a = 10
b = 5

print("Addition:", calculator.add(a, b))
print("Multiplication:", calculator.multiply(a, b))
