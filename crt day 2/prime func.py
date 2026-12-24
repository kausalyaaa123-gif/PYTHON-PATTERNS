def isprime(x):
    c=0
    for i in range(2,int(x**0.5)+1):
        if x%i==0:
            c+=1
    if c==0:
        return True
    else:
        return False
print(isprime(7))
        
