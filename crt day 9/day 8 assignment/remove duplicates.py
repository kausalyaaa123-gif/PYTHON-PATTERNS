def fun(l,i,j):
    if i==len(l)-1:
        return l
    while l[i]!=l[j] and j!=len(l)-1:
        return fun(l,i,j+1)
    if l[i]==l[j]:
        l.pop(j)
        return fun(l,i,i+1)
    return fun(l,i+1,i+2)
    
l=list(map(int,input().split()))
i=0
j=1
print(fun(l,i,j))
