# Q1. Even or Odd
#  Question: User se number input lo aur check karo Even hai ya Odd.

number = int(input("Enter a number :- "))
if number%2==0:
  print("Even Nummber!")

else :
  print("Odd Number!")  


#  Bank Management System
class bank :
  def __init__(self,name,balance):
    self.name = name
    self.__balance=balance

  def deposite(self,amount):
    if amount >= 0:
      self.__balance +=amount
      print("Deposite SuccessFully !")

    else:
      print("Invalid Amount!")

  def  withdraw(self,amount):
    if amount <= 0:
      print("Invalid Amount !")

    elif amount <= self.__balance :
        self.__balance -= amount
        print("Withdraw Successfully!")       

    else : 
      print("Invalid Balance !") 
  def get_balance(self):
    return self.__balance

  def show_details(self):
    print("Amount Holder : ",self.name)
    print("Balance :",self.__balance) 

try :
    account = bank("sidhant ",5000)
    account.show_details()
    account.deposite(2000)
    account.withdraw(1000)

    print("Final Balance : ",account.get_balance())

except Exception as e:
  print("Error : ", e)  
