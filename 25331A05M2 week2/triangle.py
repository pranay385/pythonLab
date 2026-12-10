import math
print("1.Equilateral Triangle\n 2.Isocsles Triangle\n 3.Right angled Triangle")
c=int(input("Enter choice:"))
if(c==1):
    a=float(input("Enter side:"))
    area=(math.sqrt(3)/4)*(a**2)
elif(c==2):
    a=float(input("Enter side:"))
    b=float(input("Enter base:"))
    h=math.sqrt((a*a-(b/2)**2))
    area=0.5*b*h
elif(c==3):
    b=float(input("Enter base:"))
    h=float(input("Enter height:"))
    area=0.5*b*h
else:
    print("Invalid Choice")
    area=NULL
if(area!=NULL):
    print("Area of rquired Triangle  is:",area)
