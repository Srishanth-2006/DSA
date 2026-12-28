class Solution(object):
    def nextGreaterElements(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        stk = []
        res = [-1] * len(nums)

        for i in range(2 * len(nums)):
            idx = i % len(nums)
            while stk and nums[idx] > nums[stk[-1]]:
                res[stk[-1]] = nums[idx]
                stk.pop()
            if i < len(nums):
                stk.append(idx)

        return res