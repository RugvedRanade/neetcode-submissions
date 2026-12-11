class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmp = {}

        for i in range(len(nums)):
            diff = target - nums[i]

            if diff in hashmp:
                return [hashmp[diff], i]

            hashmp[nums[i]] = i
    