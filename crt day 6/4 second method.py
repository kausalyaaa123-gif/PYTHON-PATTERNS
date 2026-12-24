l=list(map(int,input().split()))
for i in range(len(l)):
    c=0
    d=1
    for j in range(i-1,-1,-1):
        if l[j]>l[i]:
            c+=1
        else:
            break
    for k in range(i+1,len(l)):
        if l[k]>=l[i]:
            d+=1
        else:
            break
    print(i,l[i]*(c+d),sep="-")
    
    
            
