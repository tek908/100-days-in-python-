#module 
#A module is a file containing python code it can define funtions classes and vaiable that can be reused in orther python scripts using "import"
import math 
import random 
case = random.randint(1,10)
input_random = int(input("Please input the random number :"))
if input_random == case :
    print("you are the winner ")
else :
    print("You are loser")
print("The random number is :",case)
