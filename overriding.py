class Employee:
  def work(self):
    print("Employee is working !")

class Developer(Employee):
  def work(self):
    super().work()   
    print("Developer is writing code !")

d = Developer()
d.work()     

print("\n")

# Har notification ka basic structure same hai, lekin bhejne ka process alag hai.  
class Notification:
  def send(self,message):
    print("Preparing Notification !")

class EmailNotification(Notification):
  def send(self,message):
    super().send(message)
    print(f"Email sent : {message}")

class SMSNotification(Notification):
  def send(self,message):
    super().send(message)
    print(f"SMS Sent : {message}")

class WhatshapNotification(Notification):
  def send(self,message):
    super().send(message)
    print(f"SMS Sent : {message}")


notifications =[
  EmailNotification(),
  SMSNotification(),
  WhatshapNotification()
]

for notification in notifications:
  notification.send("Your OTP is 1234")
  print("------------------")

print("\n")

#3. Runtime Polymorphism (Dynamic Method Dispatch)

class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        print("Bark")

class Cat(Animal):
    def sound(self):
        print("Meow")

def make_sound(animal):
    animal.sound()

a1 = Dog()
a2 = Cat()

make_sound(a1)
make_sound(a2)