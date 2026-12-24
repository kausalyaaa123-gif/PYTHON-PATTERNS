l=list(map(int,input().split()))
k=int(input())
i=0
j=0
c=0
d=0
mx=0
while j<len(l):
    if l[j]==1:
        c+=1
        j+=1
    elif l[j]==0:
        if d<k:
            d+=1
            c+=1
            j+=1
        else:
            mx=max(mx,c)
            while l[i]==1 and c>0:
                c-=1
                i+=1
            while l[i]==0 and d>0:
                d-=1
                i+=1
            i+=1
            j+=1
            
print(mx)
