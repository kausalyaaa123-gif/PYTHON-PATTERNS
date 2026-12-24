l=list(map(int,input().split()))
p=int(input())
for i in range(0,len(l)):
    if i<p:
        l[i]=l[i]
    elif i==p:
        t=l[p]
    else:
        l[i-1]=l[i]
l[len(l)-1]=t
print(l)
