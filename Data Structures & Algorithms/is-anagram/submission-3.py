'''
brute force: 1st length -- if doesn't match, return false
1st approach: count and store character in dictionary 
and compare both, if same True.
'''

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): 
            return False
        
        s_map = {}
        t_map = {}

        for ch in s:
            if ch in s_map:
                s_map[ch] += 1
            else:
                s_map[ch] = 1
        
        for ch in t:
            if ch in t_map:
                t_map[ch] += 1
            else:
                t_map[ch] = 1
        
        if s_map == t_map:
            return True
        else:
            return False
            