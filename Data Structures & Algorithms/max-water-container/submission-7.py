"""
two pointer start and end
check min height and base and area..

"""
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = 0
        start = 0
        end = len(heights)-1
        while end > start:
            # print("start", start)
            # print("end", end)
            breadth = end-start
            length = min(heights[start], heights[end])
            curr_area = length*breadth
            # print("curr_area", curr_area)
            max_area= max(max_area, curr_area)
            if heights[start]>heights[end]:
                end = end - 1
            else:
                start = start + 1
        return max_area
        # length = 0
        # base = 0
        # result = 0
        # for i in range(len(heights)):
        #     a1 = heights[i]
        #     for j in range (i+1, len(heights)):
        #         a2 = heights[j]
        #         base = j - i
        #         length = min(a1, a2)
        #         area = length * base
        #         if area > result:
        #             result = area
        # return result