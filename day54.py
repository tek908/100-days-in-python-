class Myclassesclass:
    def __init__(self,value,name,id,school,math):
        self.value = value
        self.name =  name
        self.id  = id
        self.school = school
        self.math = math
    def display(self):
        print(f"The average for year one : {self.value}")
    def __name_user__(self):
        print(f"his name is : {self.name}")
    def __id_user__(self):
        print(f"ID: {self.id}")
    def __school_user__(self):
        print(f"His school name is :{self.school}")
    def __math__(self):
        print(f"MATH : {self.math}")
obj = Myclassesclass("C", "tek", 1001, "NUM","B")
obj.__name_user__()
obj.__id_user__()
obj.__school_user__()
obj.display()
obj.__math__()
name = ("tek",)
print(type(name))