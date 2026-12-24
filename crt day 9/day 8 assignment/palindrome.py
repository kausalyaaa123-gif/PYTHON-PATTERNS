def fun(n,s):
    if n==0:
        if s==ori:
            return True
        return False
    return fun(n//10,(s*10)+(n%10))
n=int(input())
s=0
ori=n
print(fun(n,s))
