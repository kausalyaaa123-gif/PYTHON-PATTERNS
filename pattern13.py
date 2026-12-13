p=4
q=6
for k in range(1,5):
    for i in range(1,10):
        if(i<=p):
            print("*",end=" ")
        elif(i>p and i<q):
            print("@",end=" ")
        else:
            print("$",end=" ")
    p=p-1
    q=q+1
    print()
            
