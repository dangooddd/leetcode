class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nums.sort()
        for i in reversed(range(len(nums))):
            j = i - 1
            k = 0
            # while (j !)
