l1=list(map(int,input().split()))
i=0
j=len(l1)-1
while(i<=j):
    if l1[i]%2==0:
        i+=1
    elif l1[j]%2!=0:
        j-=1
    elif l1[i]%2!=0 and l1[j]%2==0:
        l1[i],l1[j]=l1[j],l1[i]
        i+=1
        j-=1
print(l1)
 
