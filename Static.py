# @StaticsMethod
class Student:
  @staticmethod
  def hello():
    print("Hello Sidhant!")

Student.hello()    

# Use Static method to sole Calculation !
class Calculator:
  @staticmethod
  def add(a ,b):
    return a+b

  @staticmethod
  def mul(a,b):
    return a*b

print(Calculator.add(10,20))
print(Calculator.mul(4,5))  

#  Q1. Welcome Message

class Welcome:
  @staticmethod
  def wel():
    print("Welcome Message !")

Welcome.wel()    

#  Q3. Even or Odd 
class Student:
  @staticmethod
  def check(num):
    if num % 2 == 0:
      print("It is a even number ! ")
    else:
      print("Odd Number !")  

Student.check(8)      