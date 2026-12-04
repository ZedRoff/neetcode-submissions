class Solution:
    def maxArea(self, heights: List[int]) -> int:
        k1=0
        k2=len(heights)-1
        max_area = 0
        while k1 < k2:
            lowest_idx = k1 if heights[k1] < heights[k2] else k2
            total_area = heights[lowest_idx] * (k2-k1)
            if total_area > max_area:
                max_area = total_area
            else:
                if heights[k1] < heights[k2]:
                    k1 += 1
                else:
                    k2 -= 1

        return max_area
