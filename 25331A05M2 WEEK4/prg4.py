a=int(input("Enter the number:"))
b=int(input("Enter the number:"))
c=int(input("Enter the number:"))
if(a>b and a>c):
    max=a
elif(b>a and b>c):
    max=b
else:
    max=c
if(a<b and a<c):
    min=a
elif(b<a and b<c):
    min=b
else:
    min=c
print("The maximum nuber is:",max)
print("The minimum number is:",min)


    