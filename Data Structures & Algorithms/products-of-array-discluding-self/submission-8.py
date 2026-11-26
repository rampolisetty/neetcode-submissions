class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = 1
        n = len(nums)
        res = [1] * n
        # Populate left product
        for idx in range(n):
            res[idx] = res[idx] * left
            left = left * nums[idx] # For next item
        idx = n - 1
        right = 1
        while idx >= 0:
            res[idx] = res[idx] * right # left * right
            right = right * nums[idx] # For next guy
            idx -= 1
        return res
