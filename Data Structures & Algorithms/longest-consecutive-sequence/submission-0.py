'''
brute force: can't use the sorting as 0(n) is mentioned.
Now, make it into a set. then start counting from the number and see if n-1 
is in set, if it is start from there. Otherwise continue til n+1 ... 
'''
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        nums = set(nums)

        for i in nums:
            if i-1 not in nums:
                length = 1
                curr = i

                while curr + 1 in nums:
                    curr += 1
                    length +=1 
                longest = max(longest, length)
        
        return longest

