
# using if statements to to determing grades 

score = int(input("Enter your score here: "))

mark1 = 70
mark2 = 60
mark3 = 50
mark4 = 45

if score >= mark1:
 print("A -- Excellent")
elif score >= mark2 < mark1:
 print("B -- Very Good")
elif score >= mark3 < mark2:
 print("C -- Good")
elif score >= mark4 < mark3:
 print("D -- Average")
else:
 print("F -- Failed")
