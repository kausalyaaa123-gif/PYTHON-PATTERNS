s=input()
t=input()
a=[]
b=[]
for i in s:
    if i=="#" and len(a)==0:
        pass
    elif len(a)!=0 and i=="#":
        a.pop()
    elif len(a)==0 and i=="#":
        pass
    else:
        a.append(i)
for i in t:
    if i=="#" and len(b)==0:
        pass
    elif len(b)!=0 and i=="#":
        b.pop()
    elif len(b)==0 and i=="#":
        pass
    else:
        b.append(i)
print(a==b)
        
        
