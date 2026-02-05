x=int(input("Enter first number: "))
y=int(input("Enter second number: "))


def multiply(x,y):
    print(x*y)

def divide(x,y):
    print(x/y)

def menu():
    print("1. Multiply  ")
    print("1. Divide ")
    option = int(input("Enter any option "))
    return option

def dashboard():
    number = menu()
    if number == 1:
        multiply(x, y)
    elif number == 2:
        divide(x, y)
    else:
        print("Invalid option ")

dashboard()                