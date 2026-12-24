def isprime(n):
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return 0
    return 1
m=list(map(int,input().split()))
i=0
j=len(m)-1
while(i<j):
    if isprime(m[i])==0 and isprime(m[j])==1:
        m[i],m[j]=m[j],m[i]
        i+=1
        j-=1
    if isprime(m[i])==1:
        i+=1
    if isprime(m[j])==0:
        j-=1
    
print(m)
    
