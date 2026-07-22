class Solution(object):
    def containsDuplicate(self, nums):
        seen = set(nums)
        if len(nums)==len(seen):
            return False
        return True
        