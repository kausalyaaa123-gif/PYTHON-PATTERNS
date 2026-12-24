l=list(map(int,input().split()))
k=int(input())
c=0
i=0
j=0
s=0

while j<len(l):
    s+=l[j]
    while s>k:
        s-=l[i]
        i+=1
    if s<=k:
        j+=1
        if s==k:
            print(l[i:j])
            c+=1
       
            
                
print(c)
