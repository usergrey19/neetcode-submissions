class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        nums_square = [num**2 for num in nums]
        sorted_list = sorted(nums_square, reverse=False)
        return sorted_list