'''
brute force: take one nuber and check all other number
and see which matches the target.
two loops


optimised:
check the first index, store in doctionary. then will check 
next index and target - index.. if result is in dictionary, returnt 
the indices.

'''

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ''' not optimised - o(n^2) solution below
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i,j]

        '''

        '''
            optimized sol
        '''
        map = {}

        for i in range(len(nums)):
            needed = target - nums[i]
            if needed in map:
                return [map[needed], i]
            map[nums[i]] = i