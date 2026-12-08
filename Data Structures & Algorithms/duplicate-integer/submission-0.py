class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        check = set()
        for each in nums:
            if each in check:
                return True
            check.add(each)
        return False