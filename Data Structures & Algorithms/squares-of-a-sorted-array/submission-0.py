class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        nums_square = [num**2 for num in nums]
        for i in range(len(nums_square)):
            flag = 0
            for j in range(len(nums_square)-1-i):
                if nums_square[j] > nums_square[j+1]:
                    temp = nums_square[j]
                    nums_square[j] = nums_square[j+1]
                    nums_square[j+1] = temp
                    flag = 1
            if (flag == 0):
                break
        return nums_square