# dictionaries


student = {
 "name": "Jack Gray",
 "age": 23,
 "program": "Computer Science",
 "level": 400
}

for key, value in student.items():
 print(f"{key} : {value}")


# new level
new_level = int(input("Enter your current level: "))

# updated details
student['level'] = new_level

print("My new details:")
for key, value in student.items():
 print(f"{key} : {value}")


