for k in range(1,4):
    for i in range(1,6):
        if k+i<=6:
            if i<k:
                print(" ",end=" ")
            else:
                print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
        
