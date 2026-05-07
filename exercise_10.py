# classes

class Student:
 def __init__(self, name, age, program):
  self.name = name
  self.age = age
  self.program = program


#  object of class
student_A = Student("Jack Bob", 19, "Computer Engineering")


print(f"Name : {student_A.name}")
print(f"Age : {student_A.age}")
print(f"Program : {student_A.program}")