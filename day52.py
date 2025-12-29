from abc import ABC , abstractmethod 
class Animal(ABC):
    @abstractmethod 
    def make_sound(self):
        pass
class Cat(Animal):
    def make_sound(self):
        print("Meow!")
cat = Cat()
cat.make_sound()
class sound(Animal):
    def color(self):
        return "blue"
Color = color()
