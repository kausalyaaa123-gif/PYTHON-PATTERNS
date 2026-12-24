l=list(map(int,input().split()))
k=int(input())
mx=0
s=1
for i in range(k):
    s*=l[i]
mx=max(mx,s)
for i in range(k,len(l)):
    s*=l[i]
    s/=l[i-k]
    mx=max(mx,s)
print(int(mx))
