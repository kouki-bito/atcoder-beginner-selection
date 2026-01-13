
N=int(input())
a=0
number=list(map(int,input().split()))
flag=1
while flag:
	for i in range(len(number)):
		if(number[i]%2!=0):
			flag=0
			break
		number[i]/=2
		if(i==N-1):
			a+=1
			break
print(a)
