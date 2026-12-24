l=list(map(int,input().split()))
k=int(input())
mx=float("inf")
s=0
for i in range(k):
    s+=l[i]
mx=min(mx,s)
for i in range(k,len(l)):
    s+=l[i]
    s-=l[i-k]
    mx=min(mx,s)
print(mx)
