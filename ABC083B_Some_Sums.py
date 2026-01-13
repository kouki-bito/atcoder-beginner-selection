

def digit(n):
	wa=0
	while(n>0):
		wa+=int(n%10)
		n=int(n/10)
	return wa

N,A,B=map(int,input().split())

res=0
wa=0
n=1
while(n<=N):
	wa=digit(n)
	if(A<=wa<= B):
		res+=n
	n+=1
print(res)
