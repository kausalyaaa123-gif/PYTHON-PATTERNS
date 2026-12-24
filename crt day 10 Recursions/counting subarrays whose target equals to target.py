def fun(l,s,t):
    if s==t:
        c+=1
        return
    t2=s
    s+=l[0]
    t1=s
    l=l[1:]
    fun(l,t1,t)
    fun(l,t2,t)
    return
l=list(map(int,input().split()))
t=int(input())
s=0
fun(l,s,t)
print(c)
