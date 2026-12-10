class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l , r = 0, len(heights) - 1
        area = 0

        while l < r:
            h = min(heights[l], heights[r])
            w = r - l
            area = max(area, h*w)

            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
        return area
        