class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left<=right:
            middle = (left + right) // 2
            mid_val = nums[middle]

            if mid_val == target:
                return middle
            elif mid_val < target:
                left = middle + 1
            else:
                right = middle - 1

        return -1