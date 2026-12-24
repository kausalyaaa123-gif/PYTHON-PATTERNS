def fun(l,t):
    if len(l)==0 or l[-1]<=t:
        l.append(t)
        return
    if l[-1]>t:
        x=l.pop(-1)
        fun(l,t)
        l.append(x)
    return l
l=[2,3,5,7,9]
t=4
print(fun(l,t))
