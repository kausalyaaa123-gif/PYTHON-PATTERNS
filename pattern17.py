p=4
q=4
for k in range(0,9):
    for i in range(0,9):
        if(i<=p):
            print("*",end=" ")
        elif(i>p and i<q):
            print("@",end=" ")
        else:
            print("*",end=" ")
    if(k<4):
        p-=1
        q+=1
    else:
        p+=1
        q-=1
    print()
