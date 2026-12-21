def add(num1,num2):
    return(num1+num2)

def subtract(num1,num2):
    return(num1-num2)

def multiply(num1,num2):
    return(num1*num2)

def divide(num1,num2):
    return(num1/num2)

try:
    num1 = int(input("Enter your first number: "))
    num2 = int(input("Enter your second number: "))
    print("1 addition, 2 subtraction, 3 multiplication, 4 division")
    option = int(input("Enter your option: "))
    if option == 1:
        addition = add(num1,num2)
        print("The sum is", addition)
    elif option == 2:
        subtraction = subtract(num1,num2)
        print("The difference is", subtract)
    elif option == 3:
        multiplication = multiply(num1,num2)
        print("The answer is", multiplication)
    elif option == 4:
        division = divide(num1,num2)
        print("The answer is", division)
        
except ValueError:
    print("Enter a number!")
    
except ZeroDivisionError:
    print("A number cannot be divided by 0!")
