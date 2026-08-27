class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        
        result = [1] * n

        current_prefix = 1
        for i in range(n):
            result[i] = current_prefix
            current_prefix *= nums[i]

        current_suffix = 1
        for i in range(n-1, -1, -1):
            result[i] *= current_suffix
            current_suffix *= nums[i]

        return result
            