l=list(map(int,input().split()))
t=l[len(l)-1]
for i in range(len(l)-1,-1,-1):
    l[i]=l[i-1]
l[0]=t
print(l)
