class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for digit in nums:
            count[digit] = count.get(digit, 0) + 1

        res = sorted(count.keys(), key=lambda x: count[x], reverse=True)
        return res[:k]