l=list(map(int,input().split()))
k=int(input())
i=0
j=0
s=0
ans=0
while j<len(l):
    s+=l[j]
    while s>k:
        s-=l[i]
        i+=1
    if s<=k:
        j+=1
        if s==k:
            ans=max(ans,j-i)
print(ans)
