l=list(map(int,input().split()))
for i in range(len(l)-1):
    for j in range(0,len(l)-i-1):
        if l[j]>l[j+1]:
            l[j],l[j+1]=l[j+1],l[j]
        else:
            pass
print(l)
