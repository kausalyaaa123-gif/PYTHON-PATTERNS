l=list(map(int,input().split()))
t=[]
for i in range(len(l)):
    c=0
    d=0
    if i==0:
        while i<len(l) and l[i+1]>=l[i]:
            c+=1
        t.append(l[i]*(c+1))
    elif i>0 and i<len(l)-1:
        while i<len(l) and l[i+1]>=l[i]:
            c+=1
        while i>=len(l) and l[i-1]>=l[i]:
            d+=1
        t.append(l[i]*(c+d+1))
    else:
        while i>=len(l) and l[i-1]>=l[i]:
            d+=1
        t.append(l[i]*(d+1))
print(max(t))
        
    
