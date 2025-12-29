class parent:
    def parent_method(self):
        print("Method from parent")
class child1(parent):
    def child1_method(self):
        print("Method from child1")
class child2(parent):
    def child2_method(self):
        print("Method from child2")
#usage
obj1 = child1 ()
obj2 = child2 ()

obj1.parent_method()
obj2.parent_method()