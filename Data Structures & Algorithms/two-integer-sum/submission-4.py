"""
Solution:
Brute force: 
Two for loops and then return the indexes..
Time Complexity: O(n2)
Space Complexity: O(1)

Optimized:
nums [3,4,5,6,7,8,9,10,11] target: 14
First Loop:
map = {
3:0,
4:1
5 -> 2
6 -> 3
....
}
cal = target - nums[i]


"""

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # nums.sort()
        map = {}
        for i in range(len(nums)):
            map[nums[i]] = i 
        
        for i in range(len(nums)):
            cal = target - nums[i]
            if cal in map and i != map[cal]:
                return [i, map[cal]]
        
        return []
