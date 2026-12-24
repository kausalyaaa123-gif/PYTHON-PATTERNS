nums =list(map(int,input().split()))
k =int(input())
i=0
j=0
mx=0
s=0
d={}
while j<len(nums):
    d[nums[j]]=d.get(nums[j],0)+1
    s+=nums[j]
    while j-i+1>k or d[nums[j]]>1:
        s-=nums[i]
        d[nums[i]]-=1
        if d[nums[i]]==0:
            d.pop(nums[i])
        i+=1
    if j-i+1==k:
        mx=max(mx,s)
    j+=1
print(mx)
