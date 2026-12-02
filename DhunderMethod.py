# Question: Ek Student class banao jo student ka name aur age store kare. Object create hone par details print karo.

class Student:
  def __init__(self,name,age):
    self.name=name
    self.age = age

s1 = Student("Sidhant",21)

print(s1.name)
print(s1.age)


# Question 2 — __str__() 
# Question: Ek Mobile class banao. Brand store karo aur object print karne par brand show ho.

class Mobile:
  def __init__(self,brand):
    self.brand = brand

  def __str__(self):
    return f"My Mobile Brand is {self.brand}"  

s1 = Mobile("Samsung")

print(s1)

#  Question 3 — __add__() 
#  Question: Ek Number class banao. Do objects ki values ko + operator se add karo.

class Number :
  def __init__(self,value):
    self.value =value

  def __add__(self,other):
    return  f"The Addition of two value is {self.value + other.value}"

n1 = Number(40)
n2 =Number(10)

print(n1 + n2)

# 1. Shopping Cart — __len__()
# Suppose tum ek shopping app bana rahe ho. User cart mein products add karta hai aur tumhe total items pata karne hain

class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def __len__(self):
        return len(self.items)


cart = ShoppingCart()

cart.add_item("Laptop")
cart.add_item("Mouse")
cart.add_item("Keyboard")

print(len(cart))














