class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_count = 0
        n = len(nums)
        res = [0] * n
        product = 1
        total_product = 1
        for i in range(n):
            if nums[i] == 0:
                pos = i
                zero_count += 1
            else:
                total_product = total_product * nums[i]
        if zero_count > 1:
            return res
        elif zero_count == 1:
            for i in range(n):
                if i == pos:
                    res[pos] = total_product
                else:
                    res[i] = 0
        else:
            for i in range(n):
                res[i] = total_product // nums[i]
        return res