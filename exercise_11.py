# inheritance

class Person:
 def __init__(self, name, age):
  self.name = name
  self.age = age


class Student(Person):
 def __init__(self, name, age, program, level):
  super().__init__(name, age)
  self.program = program
  self.level = level


new_student = Student("McGan Nowa", 17, "Computer Science", "Freshman")

print(f"Name: {new_student.name}")
print(f"Age: {new_student.age}")
print(f"Program: {new_student.program}")
print(f"Level: {new_student.level}")