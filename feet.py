feet_inches = input("Enter feet and inches: ") #3 4
from functions import parse, convert
feet_inches_tuple = parse(feet_inches)
feet = feet_inches_tuple[0]
inches = feet_inches_tuple[1]
result = convert(feet , inches)
print("Height in meters:",result)
if result < 1:
    print("kid is too small")
else:
    print("kid can enjoy the ride")

