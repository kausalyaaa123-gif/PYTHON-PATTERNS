l=list(map(int,input().split()))
k=int(input())
i=0
j=0
d={}
mx=0
s=0
while j<len(l):
    if l[j] not in d:
        d[l[j]]=1
    else:
        d[l[j]]+=1
    j+=1
    if len(d)==k:
        s=0
        for i in d.values():
            s+=i
        mx=max(mx,s)
        d[l[i]]-=1
    i+=1
print(mx)
