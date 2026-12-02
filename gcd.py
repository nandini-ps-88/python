a=int(input("enter 1st no."))
b=int(input("enter 2nd no."))
for i in range (1,min(a,b)+1):
	if a%i==0 and b%i==0:
		gcd=i
print(gcd)
