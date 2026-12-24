s=input()
k=list(s)
l=""
for i in range(len(k)):
    for j in range(len(k)-1,-1,-1):
        if i<=j:
            k[i],k[j]=k[j],k[i]

l=''.join(k)            
print(l)
