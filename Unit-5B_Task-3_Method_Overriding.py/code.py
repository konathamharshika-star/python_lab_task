# Method Overriding

class Parent:
    def display(self):
        print("This is Parent Class")

class Child(Parent):
    def display(self):
        print("This is Child Class")

# Create object
p1 = Parent()
c1 = Child()

# Call methods
p1.display()
c1.display()
