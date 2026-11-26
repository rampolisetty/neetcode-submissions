class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = 1
        n = len(nums)
        res = [1] * n
        # Time O(n), Space O(1)
        # Populate left product
        for idx in range(n):
            res[idx] = res[idx] * left # Left product
            left = left * nums[idx] # For next item
        idx = n - 1
        right = 1
        for idx in range(n - 1, -1, -1):
            res[idx] = res[idx] * right # left * right
            right = right * nums[idx] # For next guy
        return res
