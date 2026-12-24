n=int(input())
a=n
num=n
count=0
m=0
c=0
while(n>0):
    n//=10
    count+=1
if a<2:
    print("not a circular prime")
else:
    while(m<count):
        c=0
        digit=num%10
        number=(digit*(10**(count-1)))+(num//10)
        for i in range(2,int(number**0.5)+1):
            if number % i==0:
                c+=1
                break
        if c==01:
            num=number
            m+=1
        else:
            print("not a circular prime")
            break
    else:
        print("circular prime")

    
