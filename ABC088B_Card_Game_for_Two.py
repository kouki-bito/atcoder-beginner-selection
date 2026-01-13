
N=int(input())

num=map(int,input().split())

Alice=0
Bob=0

num=list(num)
times=N
num.sort(reverse=True)


for i in range(N):
	if(i%2==0):
		Alice+=num[i]
	if(i%2==1):
		Bob+=num[i]

total=Alice-Bob

print(total)