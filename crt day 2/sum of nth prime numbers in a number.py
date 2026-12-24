n=int(input())
sum1=0
while(n>0):
    digit=n%10
    if digit==1:
        sum1+=2
    elif digit==2:
        sum1+=3
    else:
        m=3
        count=2
        while(count<=digit):
            c=0
            m+=1
            for i in range(2,m-1):
                if m%i==0:
                    c+=1
            if c==0:
                count+=1
                if(count==digit):
                    sum1+=m
    n=n//10
                
print(sum1)
            
    
