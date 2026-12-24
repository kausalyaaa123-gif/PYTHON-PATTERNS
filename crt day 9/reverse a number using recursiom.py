def fun(n,s):
    if n==0:
        return s
    return fun(n//10,(s*10)+(n%10))
r1=fun(1234,0)
print(r1)
