nums=[2,9,4,3,1]
target=5

#Brute force Approach

def twosum(nums,target):
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i]+nums[j]==target:
              return [i,j]
print(twosum(nums,target))

#Optimized Approach

def two_sum(nums,target):
    result ={}
    for i in range(len(nums)):
        complement=target-nums[i]
        if complement in result:
               return [result[complement],i ]
        else:
               result[nums[i]]=i
print(two_sum(nums,target))


