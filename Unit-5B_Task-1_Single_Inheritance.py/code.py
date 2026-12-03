# Single Inheritance

class Parent:
    def display_parent(self):
        print("This is Parent Class")

class Child(Parent):
    def display_child(self):
        print("This is Child Class")

# Create object
c1 = Child()

# Call methods
c1.display_parent()
c1.display_child()
