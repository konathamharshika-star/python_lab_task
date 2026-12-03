# Constructor (__init__) Example

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)

# Create object
s1 = Student("Harshika", 18)

# Display details
s1.display()
