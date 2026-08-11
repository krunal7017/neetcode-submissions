class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False


        count = [0] * 26

        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1
        
        for val in count:
            if val != 0:
                return False
        return True

# Solution 1
        # map = {}


        # for i in range(len(s)):
        #     map[s[i]] = i
        # for i in range(len(t)):
            
        
        # return True
        