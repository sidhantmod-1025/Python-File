
class Student:
  def __init__(self):
      self.__name = "sidhant"

  def get_name(self):
    return self.__name

s1= Student() 
print(s1.get_name()) 


# Q2. Mobile Price
# Question: Mobile की price 15000 रखो। Setter से 20000 करो और Getter से print करो।

class Mobile:
   def __init__(self):
      self.__price=15000

   def get_price(self):
       return  self.__price  
   
   def set_price(self,price):
      self.__price=price

s1= Mobile()

print("old price :- ", s1.get_price())

s1.set_price(20000)

print("New Price :- ", s1.get_price())


# Q3. Employee Salary
#  Question: Employee की salary को Getter और Setter से access और update करो। 

class Employee:
   def __init__(self):
      self.__salary= 25000

   def get_salary(self):
      return self.__salary  

   def set_salary(self,salary):
      self.__salary=salary

m1 = Employee()
print("Previous Salary :- ",m1.get_salary())

m1.set_salary(50000)

print("new Salary :- ",m1.get_salary())


# Q4. Car Color
#  Question: Car का color Red रखो। Setter से Black करो और Getter से print करो। 

class Car:
   def __init__(self):
      self.__color= "Red"

   def get_color(self):
      return self.__color 

   def set_color(self,color):
      self.__color=color

n1 = Car()
print("older color :-  ",n1.get_color()) 
n1.set_color("orange")
print("New Color :- ",n1.get_color())  


#  🟡 Level 2: Medium (Q6–Q10)
#   Question: Person की age update करो। Age 18 या उससे ज्यादा होनी चाहिए।

class Person:
   def __init__(self):
      self.__age = 22

   def get_age(self):
      return self.__age
   
   def set_age(self,age) :  
      if age>=18:
         self.__age = age

      else:
         print("Invalid Age")

p1 = Person()

print("The Older number is :- ",p1.get_age())

p1.set_age(21)
print("or dekho kab tahk aaye ggaa",p1.get_age())

#Q7. Student Marks
#  Question: Marks 0 से 100 के बीच होने चाहिए। गलत marks update नहीं होने चाहिए। 

class marks :
   def __init__(self):
      self.__marks = 85

   def get_marks(self):
      return self.__marks

   def set_marks(self,marks):
      if 0 <= marks <=100:
         self._marks =marks
      else :
         print("Invlid Marks") 

m1 = marks()

m1.set_marks(95)
print("previous Marks :- ",m1.get_marks())
m1.set_marks(120)
print("New Marks :- ",m1.get_marks())
         
#  Q10. Password Validation 
#  Question: Password कम से कम 8 characters का होना चाहिए। Getter में actual password की जगह stars दिखाओ।

class Bank :
   def __init__(self):
      self.__password="pyt65733"

   def get_password(self):
      return "*" *len(self.__password)

   def set_password(self,password):
      if len(password)>=8:
         self.__password=password
         print("Password Updated ! ")

      else:
         print("Invalid Password ! ")

m1 = Bank()
print(m1.get_password())
m1.set_password("skle1025")
print( m1.get_password())              


#  🔴 Level 3: Hard (Q11–Q15)
# Q11. ATM Machine  

class ATM :
   def __init__(self):
       self.__balance=20000

   def get_balance(self):
      return self.__balance

   def set_balance(self,balance):
      if balance >= 0:
         self.__balance=balance

      else:
         print("Invalid Balance ! ") 


   def withdraw(self,amount):
      if 0<amount <=self.__balance :
         self.__balance -= amount
         print("Withdraw Successfully !")   

      else:
         print("Insufficent Balance! ")    


m1 = ATM()
print("Check Balance",m1.get_balance())
m1.withdraw(5009)
print("Remaining Amount :- ",m1.get_balance())


#  Q12. Electricity Bill 
# nits को private variable में रखो।
class Electricity:
    def __init__(self):
        self.__units = 100

    def get_units(self):
        return self.__units

    def set_units(self, units):
        if units >= 0:
            self.__units = units
        else:
            print("Invalid Units")

    def calculate_bill(self):
        return self.__units * 5

e1 = Electricity()

e1.set_units(200)

print("Units:", e1.get_units())
print("Total Bill:", e1.calculate_bill())