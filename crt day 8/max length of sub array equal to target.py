l=list(map(int,input().split()))
k=int(input())
i=0
j=0
s=0
t=[]
ans=0
while j<len(l):
    s+=l[j]
    while s>k:
        s-=l[i]
        i+=1
    if s<=k:
        j+=1
        if s==k:
            t.append(l[i:j])
            ans=max(ans,len(l[i:j]))
for i in t:
    if len(i)==ans:
        print(i)
