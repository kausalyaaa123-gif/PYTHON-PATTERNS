a=list(map(int,input().split()))
n=int(input())
for i in range(n):
    t=a[0]
    for j in range(1,len(a)):
        a[j-1]=a[j]
    a[len(a)-1]=t
    print(a)
