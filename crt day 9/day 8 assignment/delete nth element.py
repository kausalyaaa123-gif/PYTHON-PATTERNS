def fun(l,n,i):
    if i==n:
        l.pop(i)
        return l
    else:
        return fun(l,n,i+1)
l=list(map(int,input().split()))
n=int(input())
i=0
print(fun(l,n,i))
