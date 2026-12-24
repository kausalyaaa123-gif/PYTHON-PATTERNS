def fun(s,t,i):
    global r
    if i==len(s):
        r.append(t)
        return
    t1=t.copy()
    t2=t.copy()
    t1=s[:i]+s[i].lower()+s[i+1:]
    t2=s[:i]+s[i].upper()+s[i+1:]
    s=s[1:]
    fun(s,t1,i+1)
    fun(s,t2,i+1)
    return
s=input()
t=""
r=[]
i=0
fun(s,t,i)
print(r)
