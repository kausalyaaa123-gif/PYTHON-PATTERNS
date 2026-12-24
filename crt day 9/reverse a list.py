def fun(l,i):
    if i<0:
        return
    if i>=0:
        x=l[i]
        fun(l,i-1)
        l[len(l)-i-1]=x
    return l
    
l=[2,3,4,5]
i=len(l)-1
print(fun(l,i))
