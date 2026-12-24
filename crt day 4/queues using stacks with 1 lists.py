def push(x):
    if len(q1)==0:
        q1.append(x)
    else:
        q1.append(x)
        t=q1[len(q1)-1]
        for i in range(len(q1)-1,-1,-1):
            q1[i]=q1[i-1]
        q1[0]=t
            
def pop():
    print(q1.pop(len(q1)-1))
def display():
    for i in range(len(q1)):
        print(q1[i],end=" ")
    print()
q1=[]
np=int(input())
for i in range(np):
    ip=input()
    if ip[0]=="1":
        op,a=map(int,ip.split())
        if op==1:
            push(a)
    else:
        a=int(ip)
        if a==2:
            pop()
        elif a==3:
            display()
