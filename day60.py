def add(a,b):
    return a + b 
def sub(a,b):
    return a - b 
def mul(a,b):
    return a*b
def dev(a,b):
    if b == 0:
        return f"cannot devise by zero"
    return a/b
def fac(a):
def calculartor():
    while True:
        input_calculartor =int(input("Please chooose in the option press N to exit :"))
        if input_calculartor ==  0 :
            print("Thank for using our community !!")
            break
        if input_calculartor == 5:
            input_number = float(input("Please input number :"))
            for a in range(input_number):
                return (a+1)*1
            print(f"The result : {fac(input_number)}")
        elif input_calculartor in (1,2,3,4,5):
            first =float(input("Input first  number :"))
            secend=float(input("Input secend number :"))
            if input_calculartor ==   1 :
                print(f"The result : {add(first,secend)}")
            elif input_calculartor == 2 :
                print(f"The result : {sub(first,secend)}")
            elif input_calculartor == 3:
                print(f"The result : {mul(first,secend)}")
            elif input_calculartor == 4:
                print(f"The result : {dev(first,secend)}")
        else:
            print("No valid number ")
calculartor()   