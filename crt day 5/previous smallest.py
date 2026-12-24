a=list(map(int,input().split()))
r=[]
for i in range(len(a)):
    f=0
    if i==0:
        r.append(-1)
    else:
        for j in range(i-1,-1,-1):
            if a[j]<a[i]:
                f+=1
                r.append(a[j])
                break
        if f==0:
            r.append(-1)
print(r)
        
