p=int(input("Enter principle amount:"))
t=int(input("Enter time:"))
r=int(input("Enter interest rate:"))
ci=p*(1+r/100)**t-p
print("Compound Interest:",ci)