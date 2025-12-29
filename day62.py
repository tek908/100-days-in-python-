def changecase(func):
    def myinner():
        return func().upper()
    return myinner

def myfuntions():
    return "Hello Sally"

def otherfuntions():
    return "I am speed!"
print(myfuntions())
print(otherfuntions())