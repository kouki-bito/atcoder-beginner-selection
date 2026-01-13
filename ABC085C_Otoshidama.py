N,C=map(int,input().split())

X=0
Y=0
Z=0

frag=0

for X in range(N+1):
	if(frag):
		break
	for Y in range(N-X+1):
		Z=N-X-Y
		if((X*10000+Y*5000+Z*1000)==C):
			print(str(X)+" "+str(Y)+" "+str(Z))
			frag=1
			break

if(not frag):
	print("-1 -1 -1")
			
		
			

