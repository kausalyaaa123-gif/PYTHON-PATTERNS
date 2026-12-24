def push(a,top):
    top+=1
    l[top]=a
    return top
def pop(top):
    print(l[top])
    top-=1
    return top
def display(top):
    for i in range(top+1):
        print(l[i],end=" ")
    print()
def peek(top):
    print(l[top])
def top1(top):
    print(top)
def remove(a,top):
    for i in range(top+1):
        if l[i]==a:
            ind=i
    for i in range(top+1):
        if i<ind:
            l[i]=l[i]
        elif i==ind:
            t=l[i]
        else:
            l[i-1]=l[i]
    l[top]=t
    return pop(top)
l=[0]*15
np=int(input())
top=-1
for i in range(np):
    n=input()
    if n[0]=="1" or n[0]=="6":
        op,a=map(int,n.split())
        if op==1:
            top=push(a,top)
        else:
            top=remove(a,top)
    else:
        a=int(n)
        if a==2:
            top=pop(top)
        elif a==3:
            display(top)
        elif a==4:
            peek(top)
        elif a==5:
            top1(top)
        
        
