class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n  = len(heights)
        l  = 0
        r = n-1
        #r - l is the width
        #min thign is the height
        ans = 0
        while l < r:
            curr_width = r - l
            l_bar = heights[l]
            r_bar = heights[r]
            curr_height = min(l_bar, r_bar)
            ans = max(ans, curr_width * curr_height)
            if l_bar < r_bar:
                l += 1
            else:
                r -= 1
        return ans
        