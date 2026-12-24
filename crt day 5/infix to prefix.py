d={")":-1,"/":2,"*":2,"+":1,"-":1,"^":3}
a=input()
s=a[::-1]
t=[]
r=""
for i in range(len(s)):
    if s[i].isalnum():
        r+=s[i]
    else:
        if s[i]=="(":
            while len(t)>0 and t[-1]!=")":
                r+=t.pop(-1)
            if len(t)>0:
                t.pop()
        elif s[i]==")":
            t.append(s[i])
        elif s[i] in "+-*/^":
            if len(t)==0 or d[t[-1]]<d[s[i]]:
                t.append(s[i])
            else:
                while len(t)>0 and d[t[-1]]>=d[s[i]]:
                    r+=t.pop(-1)
                t.append(s[i])
while(len(t)!=0):
    r+=t.pop(-1)
print(r[::-1])
