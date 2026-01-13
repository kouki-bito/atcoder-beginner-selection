
A=int(input())
B=int(input())
C=int(input())
X=int(input())

index=0
total=0

for i in range(A+1):
	digit3=i*500
	for m in range(B+1):
		digit2=m*100
		for n in range(C+1):
			total=n*50+digit2+digit3
			if(total==X):
				index+=1
			

print(index)	
	
