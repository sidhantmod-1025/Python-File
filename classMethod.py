class Student:
  def __init__(self,name,age):
    self.name= name
    self.age=age

  @classmethod
  def from_string(cls,data):
    name,age = data.split("-")   
    return cls(name,int(age))

s1 =Student.from_string("rahul-32")     

print(s1.name)
print(s1.age)


# 🟡 Question 2 — Medium
#Ek Employee class banao.
# Name aur salary __init__() mein hon.
# from_dict() naam ka class method banao.
# Dictionary se object create karo.

class employee :
  def __init__(self,name,salary):
    self.name =name
    self.salary =salary

  @classmethod
  def from_dict(cls,data):
    return cls(data["name"],data["salary"])  

data ={"name" :"Sidhant" ,"salary":3000000}
e1=employee.from_dict(data)
print(e1.name)
print(e1.salary)  


#   🚀 Mini Project — Student Record System  
class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    @classmethod
    def from_string(cls, data):
        name, roll, marks = data.split("-")
        return cls(name, int(roll), int(marks))

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["roll"], data["marks"])

    def display(self):
        print(f"Name: {self.name}")
        print(f"Roll Number: {self.roll}")
        print(f"Marks: {self.marks}")

    def result(self):
        if self.marks >= 40:
            print("Result: Pass")
        else:
            print("Result: Fail")


s1 = Student("Sidhant", 66, 89)

s2 = Student.from_string("Aman-33-35")

s3 = Student.from_dict({
    "name": "Rahul",
    "roll": 22,
    "marks": 75
})

print("--- Student 1 ---")
s1.display()
s1.result()

print("\n--- Student 2 ---")
s2.display()
s2.result()

print("\n--- Student 3 ---")
s3.display()
s3.result()