class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        unique_nums = set(nums)
        max_seq = []
        
        for i in range(len(unique_nums)):
            curr_max = max(unique_nums)
            max_seq.append(curr_max)
            unique_nums.remove(curr_max)
            
        if len(max_seq) >= 3:
            return max_seq[2]
        else:
            return max(max_seq)