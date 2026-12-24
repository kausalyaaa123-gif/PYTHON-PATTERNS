def fun(l,t,i):
    if i<0 or l[i]<=t:
        l.insert(i+1,t)
        print(i+1)
        return
    if l[i]>t:
        fun(l,t,i-1)
    return l
l=[2,3,5,7,9]
t=4
i=len(l)-1
print(fun(l,t,i))
