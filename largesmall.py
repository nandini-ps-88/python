mark=[60,30,10,90,20]
lar=mark[0]
small=mark[0]
for m in mark:
	if m>lar:
		lar=m
	if m<small:
		small=m
print("largest",lar)
print("smallest",small)
