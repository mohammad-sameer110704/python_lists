def majorityElement(nums):
    count = {}
    for num in nums:
        if num in count :
            count[num] = count[num] + 1
        else :
            count[num] = 1
    for value in count.value():
        if value > len(nums)/2:
            return value
nums = list(map(int,input().split()))
print(majorityElement(nums))
        