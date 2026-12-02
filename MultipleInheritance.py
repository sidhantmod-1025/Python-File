# ----------Father and Mother -------------
class Father:
  def __init__(self,father_name):
    self.father_name =father_name
    print("Father : Bussiness")
  def show(self):
    print("Father Name : ",self.father_name)  

class Mother:
  def __init__(self,mother_name):
    self.mother_name =mother_name
    print("Mother : Cooking")
  def show(self):
      print("Mother Name : ",self.mother_name)    

class Child(Father,Mother):
  def __init__(self,child_name,father_name,mother_name):
    Father.__init__(self,father_name)
    Mother.__init__(self,mother_name)

    self.child_name = child_name
    print("Child : Student") 
  def show(self):
      Father.show(self)
      Mother.show(self)
      print("Child name: ",self.child_name)  

c1 = Child("sidhant","suriender","Bandhna",)   

c1.show()

print("\n")

# ------------- Smartphone System --------------

class Camera:

    def take_photo(self):
        print("Photo captured")


class Music:

    def play_music(self):
        print("Music playing")


class Smartphone(Camera, Music):

    def make_call(self):
        print("Calling...")


phone = Smartphone()

phone.take_photo()
phone.play_music()
phone.make_call()

print("\n")
# ------------ College Management System -----------
class Student:

    def student_details(self):
        print("Name: Sidhant")
        print("Course: BCA")


class Sports:

    def sports_details(self):
        print("Sport: Cricket")


class Result(Student, Sports):

    def show_marks(self):
        print("Marks: 85")


r1 = Result()

r1.student_details()
r1.sports_details()
r1.show_marks()


print("\n")
# ----------------Online Shopping System------------------------

class Product:

    def product_details(self):
        print("Product: Laptop")
        print("Price: 50000")


class Payment:

    def make_payment(self):
        print("Payment Successful")


class Order(Product, Payment):

    def order_status(self):
        print("Order Confirmed")


o1 = Order()

o1.product_details()
o1.make_payment()
o1.order_status()