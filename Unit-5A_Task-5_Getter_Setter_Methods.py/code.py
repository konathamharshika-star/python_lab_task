# Getter and Setter Methods

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    # Getter Method
    def get_marks(self):
        return self.__marks

    # Setter Method
    def set_marks(self, marks):
        self.__marks = marks

# Create object
s1 = Student("Harshika", 85)

print("Student Name:", s1.name)
print("Original Marks:", s1.get_marks())

# Update marks
s1.set_marks(95)

print("Updated Marks:", s1.get_marks())
