n=int(input())
c=0
count=2
m=3
if(n==1):
    print(2)
else:
    while(count<n):
        m+=1
        c=0
        for i in range(2,m-1):
            if m%i==0:
                c+=1
        if c==0:
            count+=1
    print(m)
    
