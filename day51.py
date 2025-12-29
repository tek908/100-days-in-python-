class animal:
    def speak(self): return "animal sound"
class mammal(animal):
    def give_birth(self): return "live birth"
class bird(animal):
    def fly(self): return "flying"
class Bat(mammal,bird): 
    def speak(self): return "screech"
bat = Bat()
print(bat.speak())
print(bat.give_birth())
print(bat.fly())