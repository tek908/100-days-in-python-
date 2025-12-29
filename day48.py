# this is nested list 
nested_list = [
    ["john",23,"grade B"],
    ["jen",24,"grade C"],
    ["dalis",34,"grade D"]
]
#print all data
print(f"First name of student {nested_list[0][0]}")
print(f"Secend name of student {nested_list[1][0]}")
print(f"Third name of student {nested_list[2][0]}")

#looping
for i in nested_list :
    name = i[0]
    age  = i[1]
    grade = i[2]
    print(f"Name {name},Age {age},grade {grade}")
from random import randint 
empty_list = []
in_put = input("Please input items into list :")
if in_put == "":
    print("No items were entered.")
else:
    empty_list.append(in_put)
    print(f"List now contains: {empty_list}")
    