for k in range(5,0,-1):
    for i in range(5,0,-1):
        if k>=i:
            print("* ",end=" ")
        else:
            print(" ",end=" ")
    print()
