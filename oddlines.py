with open ("sample.txt","r") as src, open ("dest.txt","w") as dest:
	for n, line in enumerate(src,start=1):
		if n%2==1:
			dest.write(line)
with open("dest.txt","r") as f:
	print(f.read())
