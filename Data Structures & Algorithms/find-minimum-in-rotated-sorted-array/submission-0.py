class Solution:
    def findMin(self, nums: List[int]) -> int:
        sort_nums = sorted(nums)
        return sort_nums[0]
        