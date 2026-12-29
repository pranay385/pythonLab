n=int(input("Enter n value:"))
count=0
if(n>1):
    for i in range(2,n-1):
        if(n%i==0):
            count+=1

if(count!=0):
    print("Not a prime number")
else:
    print("It is a prime number")
