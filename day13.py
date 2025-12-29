list1 = ["apple","banana","kiwi"]
list2 = [1,2,3]
list3 = list1 + list2
print (list3)
for item in list3:
    if isinstance(item, str) and "a" in item:
        print(item)
list4 = [1, 2, 3, 4, 5]
def square(x):
    return x * x
list5 = list(map(square, list4))
print(list5)
