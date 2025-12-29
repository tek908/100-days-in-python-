def outer(x):
    def inner():
        print(x)
    return inner
f = outer(20)
for i in range(f):
    print("Hi my man on the match ")
f()

























#def outer(x):def inner():print(x)return innerf = outer(10)f()   
