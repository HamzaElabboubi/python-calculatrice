
def add(x,y):
    result = x+y
    return result

def subs(x,y):
    result = x-y
    return result

def prod(x,y):
    result = x*y
    return result

def divis(x,y):
    if y == 0:
        return "impossible to divide by 0"
    result = x/y
    return result

def operation(num1,op,num2):
    if op == "+":
        result = add(num1,num2)
    elif op =="-":
        result = subs(num1,num2)
    elif op == "*":
        result = prod(num1,num2)
    elif op == "/":
      result = divis(num1,num2)
    else:
        return "provide an operator (+,-,*,/)"
    return result
def calculator():
    print("\n----------------- Welcome to the calculator program -----------------\n")
    n1 = float(input("what's the first number : "))
    newcalc = True

    while newcalc:
        
        operator = input("Pick an operation (+,-,*,/) : ")
        n2 = float(input("what's the next number : "))

        myresult = operation(num1=n1,op=operator,num2=n2)
        print(myresult)

        choice = input(f"type 'y' to continue calculating with {myresult} or 'n'start a new calculation : ").lower()
        if choice == "y":
            n1=myresult
            
        else:
            newcalc = False 
            calculator()   
calculator()         
         
    
