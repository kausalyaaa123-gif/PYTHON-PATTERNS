s=input()
t=[]
for i in s:
    if len(t)!=0 and t[-1]==i:
        t.pop()
    else:
        t.append(i)
print("".join(t))
