s1=input()
i=0
j=len(s1)-1
c=0
while i<=j:
    if s1[i]!=s1[j]:
        c+=1
        break
        
    else:
        i+=1
        j-=1
if(c==1):
    print("not a palindrome")
else:
    print("palindrome")
