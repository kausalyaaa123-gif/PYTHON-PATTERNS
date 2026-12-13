for k in range(4,0,-1):
    for i in range(1,8):
        if i<k:
            print(" ",end=" ")
        else:
            if(k+i<=8):
                print("*",end=" ")
            else:
                print(" ",end=" ")
    print()
