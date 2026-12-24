def fun(l,i,j):
    if i>=len(l)-1:
        return l
    if j==len(l)-i-1:
        return fun(l,i+1,0)
    if l[j]>l[j+1]:
        l[j],l[j+1]=l[j+1],l[j]
    return fun(l,i,j+1)
l=list(map(int,input().split()))
i=0
j=0
print(fun(l,i,j))
