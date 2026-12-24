def fun(n):
    if n==0:
        return
    print(n-t+1)
    return fun(n-1)
t=5
print(fun(4))
