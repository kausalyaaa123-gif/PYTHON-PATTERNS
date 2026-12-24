for i in range(5,9):
    for j in range(9,4,-1):
        if j<=i:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
