s=input()
st=[]
c=0
for i in s:
    if i=="(":
        st.append(i)
    if len(st)!=0:
        if i==")" and st[-1]=="(":
            st.pop(-1)
    else:
        c+=1
c+=len(st)
print(c)
            

        
