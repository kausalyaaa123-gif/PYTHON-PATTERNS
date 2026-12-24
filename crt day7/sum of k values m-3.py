l=list(map(int,input().split()))
k=int(input())
r=[]
s=0
for i in range(k):
    s+=l[i]
r.append(s)
for i in range(k,len(l)):
    s+=l[i]
    s-=l[i-k]
    r.append(s)
print(r)
