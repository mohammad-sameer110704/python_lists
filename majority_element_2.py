def majorityElementTwo(nums):
    count = {}
    for num in nums :
        if num in count :
            count [num] = count [num] + 1
        else :
           count [num] = 1
    o = []
    for key,value in count.items() :
        if value > len(nums)/3 :
            o.append(key)
    return o
nums = list(map(int,input("Enter List Elements : ").split()))
print(majorityElementTwo(nums))
                