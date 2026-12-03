# Operator Overloading

class Addition:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value

# Create objects
a = Addition(10)
b = Addition(20)

# Overload + operator
result = a + b

print("First Number:", a.value)
print("Second Number:", b.value)
print("Addition:", result)
