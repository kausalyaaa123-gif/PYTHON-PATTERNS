l=list(map(int,input().split()))
k=int(input())
t=[]
c=0
i=0
j=0
while i<=len(l)-k:
    while j<len(l):
        t.append(l[j])
        if j-k+1<k:
            j+=1
        elif j-k+1==k:
            if len(set(t))==k:
                c+=1
            else:
                t.pop(t[0])
                i+=1
                j+=1
print(c)
