# Encapsulation: Private and Protected Variables

class Student:
    def __init__(self, name, marks):
        self.name = name
        self._marks = marks
        self.__password = "12345"

    def display(self):
        print("Student Name:", self.name)
        print("Marks:", self._marks)
        print("Password:", self.__password)

# Create object
s1 = Student("Harshika", 90)

# Display details
s1.display()
