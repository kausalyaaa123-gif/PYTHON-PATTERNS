def fun(l):
    if len(l)==0:
        return
    if len(l)>0:
        x=l.pop(-1)
        fun(l)
        l.insert(0,x)
    return l
    
l=[2,3,4,5]
print(fun(l))
