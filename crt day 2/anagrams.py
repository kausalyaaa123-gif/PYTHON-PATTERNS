s1=input()
s2=input()
d={}
c=0
for i in s1:
    if i not in d:
        d[i]=1
    else:
        d[i]+=1
for i in s2:
    if i in d:
        d[i]-=1
    else:
        d[i]=1
for i in d.values():
    if i!=0:
        c+=1
    else:
        c=0
if(c==0):
    print("anagrams")
else:
    print("not an anagram")
