l=list(map(int,input().split()))
p=int(input())
for i in range(len(l)-1,-1,-1):
    if i>p:
        l[i]=l[i]
    elif i==p:
        t=l[p]
    else:
        l[i+1]=l[i]
l[0]=t
print(l)
