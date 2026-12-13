for k in range(4,0,-1):
    for i in range(4,0,-1):
        if i<=k:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
