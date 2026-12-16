class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        unique_nums = set(nums)
        max_seq = []
        
        for _ in range(min(3, len(unique_nums))):
            curr_max = max(unique_nums)
            max_seq.append(curr_max)
            unique_nums.remove(curr_max)
            
        return max_seq[2] if len(max_seq) == 3 else max_seq[0]