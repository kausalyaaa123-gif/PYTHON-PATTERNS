s=input()
d={}
i=0
j=0
mx=0
while j<len(s):
    if s[j] in d:
        d[s[j]]+=1
    else:
        d[s[j]]=1
    for k,l in d.items():
        if l==0:
            d.pop(k)
    if len(d)==j-i+1:
        mx=max(mx,j-i+1)
        j+=1
    else:
        d[s[j]]-=1
        i+=1
        j+=1
