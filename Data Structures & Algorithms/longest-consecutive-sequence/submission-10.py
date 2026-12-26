class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        count = 1
        longest = 1
        if len(nums) < 1:
            return 0
            
        for num in range(len(nums)-1):
            if nums[num + 1] == nums[num] + 1:
                count += 1
                longest = max(count, longest)
            elif nums[num + 1] == nums[num]:
                continue
            else:
                count = 1
        return longest