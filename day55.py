#parent class
class Animal:
    def speak(self):
        print("the dog can make a sound")
class dog(Animal):
    def bark(self):
        print("Woffffffff")
my_dog = dog()
my_dog.speak()
my_dog.bark()
