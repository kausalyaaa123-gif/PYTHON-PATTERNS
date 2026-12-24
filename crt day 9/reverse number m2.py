import math
def fun(n,d,s):
    if n==0:
        return s
    r=n%10
    s=s+(r*(10**(d-1)))
    n//=10
    d=d-1
    return fun(n,d,s)
r1=fun(1234,int(math.log10(1234))+1,0)
print(r1)
