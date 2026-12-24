nums=list(map(int,input().split()))
i=0
j=0
mx=0
nums.sort()
while j<len(nums):
    while nums[j]-nums[i]>1:
        i+=1
    if nums[j]-nums[i]==1:
        mx=max(mx,j-i+1)
    j+=1
return mx



        
