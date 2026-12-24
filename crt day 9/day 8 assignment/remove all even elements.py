def fun(l,i):
    if i>len(l)-1:
        return l
    if l[i]%2==0:
        l.pop(i)
        return fun(l,i)
    return fun(l,i+1)
l=list(map(int,input().split()))
i=0
print(fun(l,i))
