l=list(map(int,input().split()))
r=[]
for i in range(len(l)):
    sum1=0
    for j in range(i,len(l)):
        sum1+=l[j]
        r.append(sum1)
print(r)
