l=list(map(int,input().split()))
t=[]
s=[]
r=[]
i=len(l)-1
while i>=0:
    while len(t)!=0 and t[-1]<=l.count(l[i]):
        t.pop()
        s.pop()
    if len(t)==0:
        r.append(-1)
        s.append(l[i])
        t.append(l.count(l[i]))
    elif t[-1]> l.count(l[i]):
        r.append(s[-1])
        s.append(l[i])
        t.append(l.count(l[i]))
    i-=1
print(r[::-1])
        
        
        
        
    
