def fun(l,t):
    global r
    if len(l)==0:
        r.append(t)
        return
    t1=t.copy()
    t2=t.copy()
    t1.append(l[0])
    l=l[1:]
    fun(l,t1)
    fun(l,t2)
    return
l=list(map(int,input().split()))
t=[]
r=[]
fun(l,t)
print(r)
