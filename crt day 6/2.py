l=list(map(int,input().split()))
t=[]
for i in range(len(l)):
    c=0
    if i==0:
        t.append(1)
    elif i==1:
        if l[i]<l[i-1]:
            t.append(1)
        else:
            t.append(2)
    else:
        for j in range(i-1,-1,-1):
            if l[j]<l[i]:
                c+=1
            else:
                break
        t.append(c+1)
print(t)
            
                
        

    
