def push(a):
    while(len(q1)!=0):
        q2.append(q1.pop(len(q1)-1))
    q1.append(a)
    while(len(q2)!=0):
        q1.append(q2.pop(len(q2)-1))
def pop():
    print(q1.pop(len(q1)-1))
def display():
    for i in range(len(q1)):
        print(q1[i],end=" ")
    print()
q1=[]
q2=[]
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
