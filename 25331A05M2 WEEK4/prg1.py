even=0
odd=0
for i in range(1,201):
    if(i%2==0):
        print(i,end=" ")
        even+=1
    else:
        odd+=1
print("The no.of even numbers are:",even)
print("The no.of odd numbers are:",odd)