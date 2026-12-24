s=input()
pos=int(input())
t=[]
c=-1
for i in range(len(s)):
    if len(t)==0:
        t.append(i)
    if s[i]=="[":
        t.append(s[i])
        c+=1
    elif s[i] not in "]":
        t.append(s[i])
        c+=1
    elif s[i]=="]":
        while len(t)!=0 and t[s[i]]!="[":
            t.pop()
            c-=1
        if len(t)!=0:
            a=t.pop()
            if s[pos]==a:
                print(c)
                break
