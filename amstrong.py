num=int(input("enter the no :"))
temp=num
sum=0
while temp>0:
	digit=temp%10
	sum=sum+digit**3
	temp=temp//10
if sum==num:
	print("amstrong no.")
else:
	print("not an amstrong no.")



