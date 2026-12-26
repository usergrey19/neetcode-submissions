class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        is_duplicate = False
        nums.sort()
        for num in range(len(nums)-1):
            if nums[num] == nums[num + 1]:
                is_duplicate = True
                break
        return is_duplicate