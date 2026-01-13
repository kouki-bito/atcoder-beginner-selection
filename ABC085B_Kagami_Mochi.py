N=int(input())

my_list=[0]*N
num=1
for i in range(N):
	my_list[i]=int(input())

my_list.sort(reverse=True)

for i in range(N-1):
	if(my_list[i]==my_list[i+1]):
		continue
	num=num+1
print(num)