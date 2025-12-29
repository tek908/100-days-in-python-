def calculator():
    print("calculator")
    num1=float(input("First number :"))
    op  = input(" + - * / :")
    num2 =float(input("First number :"))
    if op == "+":
        result = num1 + num2 
    elif op == "-":
        result = num1-num2
    elif op == "*":
        result = num1*num2
    elif op == "/":
        if num2 == 0 :
            print("Cannot devise by ZERO")
            return 
        result = num1/num2
    print("result:",result) 
calculator()     