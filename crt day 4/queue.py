def enqueue(a,r):
    r+=1
    l[r]=a
    return r
def display(f,r):
    for i in range(f,r+1):
        print(i)
def dequeue(f):
    print(l[f])
    f+=1
    return f
def rear(r):
    print(l[r])
def front(f):
    print(l[f])
r=-1
f=0
np=int(input())
l=[0]*15
for i in range(np):
    ip=input()
    if ip[0]=="1":
        op,a=map(int,ip.split())
        if ip[0]=="1":
            r=enqueue(a,r)
    else:
        if ip=="2":
            f=dequeue(f)
        elif ip==3:
            display(f,r)
        elif ip==5:
            rear(r)
        else:
            front(f)
