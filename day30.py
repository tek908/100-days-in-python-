def outer():
    message = "Enclosing scope"
    def inner():
        message="Local scope"
        print("Inner ",message)
    inner()
    print("Outer",message)
message = "Global Scope"
outer()
print("GLobal",message)
import datetime

x = datetime.datetime.now()
print("this month is :",x.month)
print("this year is  :",x.year)
print("this day is :",x.strftime("%A"))