l=list(map(int,input().split()))
r=[]
f=0
for i in range(len(l)):
    f=0
    for j in range(i+1,len(l)):
        if l[j]<l[i]:
            f+=1
            r.append(l[j])
            break
    if f==0:
        r.append(-1)
print(r)
