# Instance, Class and Static Methods

class Student:
    college = "ABC Engineering College"

    def __init__(self, name):
        self.name = name

    # Instance Method
    def display(self):
        print("Student Name:", self.name)

    # Class Method
    @classmethod
    def college_name(cls):
        print("College Name:", cls.college)

    # Static Method
    @staticmethod
    def message():
        print("Welcome to Python Programming")

# Create object
s1 = Student("Harshika")

# Call methods
s1.display()
Student.college_name()
Student.message()
