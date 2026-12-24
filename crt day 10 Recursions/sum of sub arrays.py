def fun(l,s):
    global r
    if len(l)==0:
        r.append(s)
        return
    t2=s
    s+=l[0]
    t1=s
    l=l[1:]
    fun(l,t1)
    fun(l,t2)
    return
l=list(map(int,input().split()))
s=0
r=[]
fun(l,s)
print(r)
