# Q1. Person and Student
class Person:
  def __init__(self,name,age):
    self.name =name
    self.age = age

  def display(self):
     print("Name : ",self.name)
     print("Age : ",self.age)

class student(Person):
  def __init__(self,name,age,course):
    super().__init__(name,age)
    self.course =course
  def show_course(self):
    print("Course : ",self.course)  

s1 = student("Sidhant",22,"BCA")   

s1.display()
s1.show_course()

print("\n")
#  Q2. Vehicle and Car

class vehicle:
  def __init__(self,brand,speed):
    self.brand = brand
    self.speed =speed
  def show_details(self):
    print("Brand : ",self.brand)
    print("Speed : ",self.speed)

class car(vehicle):
  def __init__(self,brand,speed,fuel_type):    
    super().__init__(brand,speed)
    self.fuel_type = fuel_type

  def show_fuel(self):
    print("Fuel :", self.fuel_type)

c1 = car("Toyota",128,"Pertol")

c1.show_details()
c1.show_fuel()

print("\n")

#  Q3. Employee Salary System

class employee:
  def __init__(self,name,employee_id):
    self.name =name
    self.employee_id = employee_id
  def show_employee (self):
    print("Name :",self.name)
    print("employee_id :",self.employee_id)

class manager(employee):
  def __init__(self,name,employee_id,department,salary):
    super().__init__(name,employee_id)

    self.department =department
    self.salary =salary

  def show_manager(self):
    print("Department : ",self.department)
    print("Salary : ",self.salary)

e1 =manager("Sidhant Modi",101,"IT",50000)

e1.show_employee()
e1.show_manager()

print("\n")

# Q4. Bank Account

class Bankaccount:
  def __init__(self,account_holder,balance):
    self.account_holder = account_holder
    self.balance = balance

  def deposite(self,amount):
    self.balance +=amount
    print("New Balance : ",self.balance)

class  SavingsAccount(Bankaccount):     
  def __init__(self, account_holder, balance,interest_rate):
    super().__init__(account_holder, balance)

    self.interest_rate =interest_rate

  def calculate_interest(self):
    interest = self.balance * self.interest_rate / 100
    print("Interest :",interest)

account = SavingsAccount("Sidhant", 10000, 5)

account.deposite(2000)
account.calculate_interest()    
    
  