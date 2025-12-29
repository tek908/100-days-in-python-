#basic example of inheritance 
#parent class
class Animal:
    def __init__(self,name):
        self.name = name

    def sound(self):
        print("Some generic sound")

#child class
class Cat(Animal):
    def sound(self):
        print(f"{self.name} say Meuw")
#Another child class 
class Dog(Animal):
    def sound(self):
        print(f"{self.name} say Woof")
 #using the class 
cat=Cat("Kitty")
cat.sound()
dog = Dog("max")
dog.sound()
