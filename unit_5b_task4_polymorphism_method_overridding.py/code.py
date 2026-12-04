# Polymorphism using Method Overriding

class Animal:
    def sound(self):
        print("Animals make sounds")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

# Create objects
a1 = Animal()
d1 = Dog()
c1 = Cat()

# Call methods
a1.sound()
d1.sound()
c1.sound()
