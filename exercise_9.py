# functions

import math

def calculate_area():
 radius = float(input("Enter the radius of the circle: "))
 area = math.pi * (radius ** 2)
 return area


A = calculate_area()
print(A)