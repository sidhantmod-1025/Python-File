class employee:
  companyname = "Deloite" # Class Variable 


  def __init__(self,name):
    self.name=name             # Instance Variable
    self.raise_amount=0.02
    self.salary=1000000

  def showDet(self):
    print(f"The name of the employee is {self.name} and the Company name is {self.companyname} and raise amount in {self.raise_amount} and the salary is {self.salary}")  

emp1=employee("sidhant")
emp2=employee("Khushant")
emp2.companyname="Samsung"

emp1.showDet()
emp2.showDet()



#1. Student Management System
#Class variable: college, course
#nstance variable: name, roll_no, marks
#Features: Add students, display marks.

class Student:
  collegeName ="M.D.U"
  course ="BCA"
  def __init__(self,name):
    self.name=name
    self.rollNumber=66
    self.marks =89
  def show(self):
    print(f"The Student Name is {self.name} and the college name is {self.collegeName} the roll Number is {self.rollNumber} and the Marks is {self.marks}")  

s1 = Student("Sidhant Kumer !")
s2 = Student("Khushant")
s2.rollNumber=88
s2.marks = 90
s1.show() 
s2.show() 

#  Let's build a Bank Account System 

class Bank:
  bank_Name ="Punjab Natonal Bank "
  def __init__(self,name ,balance):
    self.name = name
    self.balance = balance

  def show(self):
    print(f" The name of the bank is {self.bank_Name} The name of the customer is { self.name} and his balance is {self.balance}")  
  
b1 = Bank("Sidhant",50000)
b1.show()