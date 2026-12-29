count=0
def prime(n,i):
    global count
    if(i>n):
        return 
    if(n%i==0):
        count+=1
    return prime(n,i+1)

n=int(input("Enter n value:"))
prime(n,2)
if(count==1):
    print("It is a prime number")
else:
    print("Not a prime number")
