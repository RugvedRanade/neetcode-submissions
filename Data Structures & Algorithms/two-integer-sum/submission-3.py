class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmp = {}

        for i, n in enumerate(nums):
            diff = target - n

            if diff in hashmp:
                return [hashmp[diff], i]

            hashmp[n] = i