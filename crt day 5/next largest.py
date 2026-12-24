a=list(map(int,input().split()))
r=[]
f=0
for i in range(len(a)):
    f=0
    for j in range(i+1,len(a)):
        if a[j]>a[i]:
            f+=1
            r.append(a[j])
            break
    if(f==0):
        r.append(-1)
print(r)
    
