class Student:
  def __init__(self):
     self.name="Sidhant"
     self._age=21
     self.__marks=65

  def show(self):
     print("Name :- ",self.name)
     print("Age :- ",self._age)
     print("Marks :- ",self.__marks)

s1 = Student()
s1.show()     

#  Q2. Mobile Information
#  Question: Ek Mobile class banao:

# - Public: brand = "Motorola"
#- Protected: _price = 18000
#- Private: __password = 1234
#Object ki help se teeno access karne ki koshish karo.

class Mobile:
   def __init__(self):
      self.brand ="Motrolo"
      self._price =18000
      self.__password =1234

   def show(self):
      print("Password :- ",self.__password)

m1 = Mobile()
m1.show      
