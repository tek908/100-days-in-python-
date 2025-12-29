class Father:
    def skills(self):
        print("I love gardening")
class Mother:
    def skills(self):
        print("I love cooking")
class Child(Father,Mother):
    def skills(self):
        Father.skills(self)
        Mother.skills(self)
        print("I love sports")
tom = Child()
tom.skills()