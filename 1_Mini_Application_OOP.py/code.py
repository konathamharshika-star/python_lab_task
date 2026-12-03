# Mini Application using OOP - Student Management System

class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("\nStudent Details")
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)

    def result(self):
        if self.marks >= 40:
            print("Result: Pass")
        else:
            print("Result: Fail")


# Create object
name = input("Enter Student Name: ")
roll_no = input("Enter Roll Number: ")
marks = int(input("Enter Marks: "))

s1 = Student(name, roll_no, marks)

# Display details
s1.display()
s1.result()
