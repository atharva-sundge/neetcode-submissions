class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        h = len(nums) - 1

        while l < h:
            mid = (l+h)//2
            print(mid)
            print("l before:", l)
            print("h before:", h)

            if nums[mid] > nums[h]:
                l = mid +1
                print("l after:", l)
            else:
                h = mid
                print("h after:", h)
        return nums[l]
        