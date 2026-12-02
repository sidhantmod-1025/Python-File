# Problem: Ek school mein Student, Teacher aur Principal hain. Teeno ki common information Name aur Age hai.
"""
class School :
  def __init__(self,name,age):
    self.name = name
    self.age = age

  def show (self):
    print("Name :",self.name)
    print("Age :",self.age)

class Student(School):
  def study(self):
    print("I am a Student")      

class Teacher(School):
  def teach(self):
    print("I am Teacher")

class Principal(School):
  def manage(self):
    print("I am a principal ")

s= Student("Sidhant",21)
t =Teacher("Rahul",32)
q =Principal("Amit",43)

s.show()
s.study()

t.show()
t.teach()

q.show()
q.manage()
"""
"""
# 2. Bank Management System

# Parent Class
class BankAccount:

    def __init__(self, holder, balance):
        self.holder = holder
        self.balance = balance

    def check_balance(self):
        print("Account Holder:", self.holder)
        print("Balance:", self.balance)

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)
        print("New Balance:", self.balance)


# Child Class 1
class SavingAccount(BankAccount):

    def calculate_interest(self):
        print("Saving Account Interest: 5%")


# Child Class 2
class CurrentAccount(BankAccount):

    def business_transaction(self):
        print("Business Transaction Enabled")


# Child Class 3
class SalaryAccount(BankAccount):

    def salary_credit(self):
        print("Monthly Salary Credited")


# Object
s = SavingAccount("Sidhant", 50000)

s.check_balance()
s.deposit(5000)
s.calculate_interest()

print("----------------")

c = CurrentAccount("Rahul", 80000)

c.check_balance()
c.business_transaction()

print("----------------")

a = SalaryAccount("Amit", 40000)

a.check_balance()
a.salary_credit()
"""

# ----------Hybride----------
# Parent Class
class HospitalPerson:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_details(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Child Class 1
class Doctor(HospitalPerson):

    def check_patient(self):
        print("Doctor is checking patient")


# Child Class 2
class Nurse(HospitalPerson):

    def provide_care(self):
        print("Nurse is providing care")


# Child Class 3
class Patient(HospitalPerson):

    def show_disease(self):
        print("Patient has fever")


# Hybrid Inheritance
class SeniorMedicalOfficer(Doctor, Nurse):

    def manage_hospital(self):
        print("Managing Hospital")


# Object
s = SeniorMedicalOfficer("Sidhant", 35)

s.show_details()
s.check_patient()
s.provide_care()
s.manage_hospital()