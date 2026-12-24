s=input()
k=3
i=0
j=0
d={}
mx=0
while j<len(s):
    d[s[j]]=d.get(s[j],0)+1
    
    while(len(d)>k):
        d[s[i]]-=1
        if d[s[i]]==0:
            d.pop(s[i])
        i+=1
    if len(d)==k:
        print(i,j)
        mx=max(mx,j-i+1)
    j+=1
print(mx)
