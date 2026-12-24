numbers=list(map(int,input().split()))
target=int(input())
s=0
i=0
j=len(numbers)-1
while i<j:
    s=numbers[i]+numbers[j]
    if s==target:
        return i+1,j+1
    elif s>target:
        j-=1
    elif s<target:
        i+=1
        
