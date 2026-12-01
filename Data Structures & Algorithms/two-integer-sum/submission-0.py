class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, x in enumerate(nums):
            cp = target - x
            if cp in seen:
                return [seen[cp], i]
            seen[x] = i