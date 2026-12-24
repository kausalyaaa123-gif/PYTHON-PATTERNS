s=input()
t=[]
x=""
r=""
for i in s:
    if i.isalpha():
        t.append(i)
m=len(t)+1
for j in s:
    if j.isalpha():
        m=m-1
        r=r+x[::-1]
        r=r+t[m-1]
        x=""
    else:
        x=x+j
r=r+x
print(r)
