p=1
for k in range(1,8):
    for i in range(1,6):
        if i<=p:
            print("@",end=" ")
        else:
            print("*",end=" ")
    if k>3:
        p=p-1
    else:
        p=p+1
    print()
        
