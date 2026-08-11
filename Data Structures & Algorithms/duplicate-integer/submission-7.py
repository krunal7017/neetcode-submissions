'''
brute force: use two loops - pick one element and compare with other
if equal -> true

better optimised version:
as we move through array if value is already seen before return true
otherwise store it
if loop finishes - return false
'''

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        '''
        1st solution
        
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                if  nums[i] == nums[j]:
                    return True
        return False
        '''

        '''
        2nd solution
        '''
        seen = set()
        for i in nums:
            if i in seen:
                return True
            seen.add(i)
        else:
            return False






