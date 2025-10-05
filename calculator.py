def add(a,b):
    return a+b

def sub(a,b):
    return a+b

def multi(a,b):
    return a+b

def div(a,b):
    return a+b

def calculator(x,y):
    operator = input("Please enter an operator (+,-,*,/) :")
    if operator == "+":
        print(add(x,y))
        
    elif operator == "-":
        print(sub(x,y))
        
    elif operator == "*":
        print(multi(x,y))
        
    elif operator == "/":
        print(div(x,y))
        
    else:
        print("Please enter a valid opeator like +, -, *, /")


num1 = int(input("Please enter the first number :"))
num2 = int(input("Please enter the second number :"))

calculator(num1,num2)
