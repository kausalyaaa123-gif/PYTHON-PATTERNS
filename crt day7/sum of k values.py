l=list(map(int,input().split()))
k=int(input())
r=[]
for i in range(len(l)-2):
    s=0
    for j in range(i,i+k):
        s+=l[j]
    r.append(s)
print(r)
