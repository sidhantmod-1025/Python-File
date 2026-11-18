def my_decorator(func):

    def wrapper():
        print("Welcome to Python")
        func()
        print("End Code")

    return wrapper


@my_decorator
def hello():
    print("Hello Sidhant!")

hello()

#Q2. Before and After Decorator
 #Ek decorator banao jo function se pehle Starting aur baad mein Completed print kare.

def sec_deco(a):


    def code():
        print("Starting")
        a()
        print("Completed")
    return code

@sec_deco
def simple():
    print("I am Studying Python")

simple()        

#Q3. Function ka naam print karo 
# Decorator ka use karke function ka naam print karo.

def you_deco(b):
    def name():
        print("Function name",b.__name__)
        b()

    return name

@you_deco
def funName():
    print("This is a function name")
funName()    


# Q4. Decorator with Arguments
def my_decor(funt):
    def wrapper(*args,**kwargs):
        funt(*args,**kwargs)
        print("Function Endded")

    return wrapper
@my_decor
def add(a,b):
    print("Addition :", a+b)

add(10,20)  


#  Q6. Even Number Checker 
# Decorator banao jo check kare ki function se return hone wala number even hai ya odd.
 
def check_even(func):
    def wrapper(*args,**kwargs):

        result=func(*args,**kwargs)

        if result%2==0:
            print("Even number")
        else:
            print("Odd Number")

        return result
    return wrapper

@check_even
def check():
    num =int(input("Enter a number :- "))
    return num
    

check()            


# Level 3: Hard
# Q7. Execution Time Calculator
# Decorator banao jo function ka execution time calculate kare.

import time

def timer(func):

    def wrapper(*args, **kwargs):

        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        print("Execution Time:", end - start)

        return result

    return wrapper


@timer
def calculate():
    time.sleep(2)
    print("Calculation Done")


calculate()

# Q8. Login Authentication
#  Decorator banao jo check kare ki user login hai ya nahi 
def login_required(func):

    def wrapper(user):

        if user == "admin":
            func(user)
        else:
            print("Access Denied! Please Login.")

    return wrapper


@login_required
def dashboard(user):
    print("Welcome to Dashboard:", user)


dashboard("admin")
dashboard("guest")

# Q9. Multiple Decorators
#  Ek function par do decorators apply karo.

def first(func):

    def wrapper():
        print("First Decorator")
        func()

    return wrapper


def second(func):

    def wrapper():
        print("Second Decorator")
        func()

    return wrapper


def third(func):
    def wrapper():
        print("Third Decorator")
        func()

    return wrapper   


@first
@second
@third

def hello():
    print("Hello Python")


hello()