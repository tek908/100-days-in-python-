class Parent:
    def common(self):
        print("Common method")
class Child1(Parent):
    def Uniquel1(self):
        print("Child1")
class Child2(Parent):
    def Uniquel2(self):
        print("Child2")
c1 = Child1()
c2 = Child2()
c1.common()
c1.Uniquel1()
c2.common()
c2.Uniquel2()