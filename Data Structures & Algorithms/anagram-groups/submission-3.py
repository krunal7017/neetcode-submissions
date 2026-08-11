'''
brute force: go through each word. sort it. store the sorted
word in dict key and dict value as original string.
keep going through all the words and return the dict value in a 
list at the end. 

dict, array, hash, sorting, etc..

1) sort
2) sorted result into key
3) if key not in dict, create empty list
4) append original word to that list
5) return all grouped list
'''

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for word in strs:
            key = "".join(sorted(word))
            if key not in groups:
                groups[key] = []
            groups[key].append(word)
            
        return list(groups.values())
        









