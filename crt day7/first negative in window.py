l=list(map(int,input().split()))
k=int(input())
i=0
j=0
t=[]
r=[]
while i<=len(l)-k:
    while j<len(l):
        if l[j]<0:
            t.append(l[j])
        if j-i+1<k:
            j+=1
        elif(j-i+1==k):
            if len(t)!=0:
                r.append(t[0])
                if (t[0]==l[i]):
                    t.pop(0)
        else:
            r.append(0)
        i+=1
        j+=1
print(r)
            
    
