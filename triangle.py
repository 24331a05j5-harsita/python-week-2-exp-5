import math
a=float(input("enter the side a of the triangle:"))
b=float(input("enter the side b of the tiangle:"))
c=float(input("enter the side c of the triangle:"))
s=(a+b+c)/2
area=math.sqrt(s*(s-a)*(s-b)*(s-c))
print("the area of the triangle is:",area)
        
