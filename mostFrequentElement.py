class Solution:
    def mostFrequentElement(self, nums):
        freq={}
        for num in nums:
            if num in freq:
                freq[num] += 1
            else :
                freq[num]=1
        hf = 0
        ans = None
        for num,count in freq.items():
            if count > hf or (count == hf and num < ans):
                hf = count
                ans = num
        return ans
     