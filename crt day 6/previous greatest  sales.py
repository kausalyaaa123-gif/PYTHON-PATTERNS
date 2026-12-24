l=list(map(int,input().split()))
i=0
t=[]
r=[]
while i>=0 and i<len(l):
    while len(t)!=0 and l[t[-1]]<=l[i]:
        t.pop()
    if len(t)==0:
        t.append(i)
        r.append(i-(-1))
    elif l[t[-1]]>l[i]:
        t.append(i)
        r.append(t[-1]-t[-2])
    i+=
print(r)
        
