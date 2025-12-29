try:
    #try to divide 100 by user input
    num = float(input("Enter a number:"))
    print("Result:",100/num)
except ValueError:
    #if input is not a number 
    print("Please enter a valid number.")
except ZeroDivisionError:
    #if input is zero
    print("Cannot divide by zero.")
finally:
    #Always runs
    print("DONE!!")