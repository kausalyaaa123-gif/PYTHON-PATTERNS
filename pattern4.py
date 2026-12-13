for k in range(5,1,-1):
    for i in range(1,6,1):
        if i>=k:
            print("@",end=" ")
        else:
            print("$",end=" ")
    print("\n")
