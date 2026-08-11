class Solution:
    def maxArea(self, heights: List[int]) -> int:
        length = 0
        base = 0
        result = 0
        for i in range(len(heights)):
            a1 = heights[i]
            for j in range (i+1, len(heights)):
                a2 = heights[j]
                base = j - i
                length = min(a1, a2)
                area = length * base
                if area > result:
                    result = area
        return result