s=input()
t=input()
k=len(t)
i=0
j=0
d={}
c=0
for i in t:
    if i  not in d:
        d[i]=1
    else:
        d[i]+=1
i=0
j=0
while i<=len(s)-k:
    while j<len(s):
        if s[j] in d:
            d[s[j]]-=1
        if j-i+1<k:
            j+=1
        elif j-i+1==k:
            f=0
            for m in d.values():
                if m!=0:
                    f+=1
                    break
            if f!=1:
                c+=1
            if s[i] in d:
                d[s[i]]+=1
            i+=1
            j+=1
print(c)
