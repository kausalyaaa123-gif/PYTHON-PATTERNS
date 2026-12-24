l=list(map(int,input().split()))
k=int(input())
c=0
i=0
j=0
s=0
while i<len(l):
    while j<len(l):
        if s<k:
            s+=l[j]
            j+=1
        elif s==k:
            c+=1
            j+=1
            s+=l[j]
        elif s>k:
            s-=l[i]
            i+=1
            if s==k:
                c+=1
                j+=1
                s+=l[j]
print(c)
