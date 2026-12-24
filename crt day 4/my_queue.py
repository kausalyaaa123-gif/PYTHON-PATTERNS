def enqueue(a,r):
    r+=1
    l[r]=a
    return r
def dequeue(f):
    print(l[f])
    f+=1
    return f
def display(f,r):
    for i in range(f,r+1):
        print(l[i],end=" ")
    print()
def rear(r):
    print(r,l[r])
def front(f):
    print(f,l[f])
def remove(a,r,f):
    for i in range(f,r+1):
        if l[i]==a:
            ind=i
            break
    for i in range(r,f-1,-1):
        if i>ind:
            l[i]=l[i]
        elif i==ind:
            t=l[i]
        else:
            l[i+1]=l[i]
    l[f]=t
    return dequeue(f)
        
        
r=-1
f=0
np=int(input())
l=[0]*15
for i in range(np):
    ip=input()
    if ip[0]=="1" or ip[0]=="4":
        op,a=map(int,ip.split())
        if op==1:
            r=enqueue(a,r)
        else:
            f=remove(a,r,f)
    else:
        a=int(ip)
        if a==2:
            f=dequeue(f)
        elif a==3:
            display(f,r)
        elif a==5:
            rear(r)
        else:
            front(f)
