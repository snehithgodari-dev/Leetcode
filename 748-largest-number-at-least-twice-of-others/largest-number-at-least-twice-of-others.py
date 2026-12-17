class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        x = max(nums)
        for i in nums:
            if i != x and x < 2*i:
                return -1
        return nums.index(x)
            
        