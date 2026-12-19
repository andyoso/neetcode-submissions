class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        max_area = 0
        while l < r:
            current_height = min(heights[l], heights[r])
            current_width = r - l
            current_area = current_height * current_width
            max_area = max(max_area, current_area)
            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
        return max_area