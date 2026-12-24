s=input()
t=[]
for i in s:
    if i.isalnum():
        t.append(i)
    else:
        t.append("("+t.pop(-2)+i+t.pop(-1)+")")
for i in t:
    print(i)
    
