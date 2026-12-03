# Multiple and Multilevel Inheritance

# Multiple Inheritance
class Father:
    def father_name(self):
        print("Father: Ramesh")

class Mother:
    def mother_name(self):
        print("Mother: Sita")

class Child(Father, Mother):
    def child_name(self):
        print("Child: Harshika")

# Multilevel Inheritance
class Grandparent:
    def show_grandparent(self):
        print("This is Grandparent Class")

class Parent(Grandparent):
    def show_parent(self):
        print("This is Parent Class")

class Student(Parent):
    def show_student(self):
        print("This is Student Class")

# Create objects
c1 = Child()
s1 = Student()

# Multiple Inheritance
print("Multiple Inheritance:")
c1.father_name()
c1.mother_name()
c1.child_name()

# Multilevel Inheritance
print("\nMultilevel Inheritance:")
s1.show_grandparent()
s1.show_parent()
s1.show_student()
