"""
Algorithm:
Create a hashtable with key as element and value as number of occurance
Sort it based on the value
return top k keys of the hashtable

time: O(n)
Space: O(n)

"""
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        res = []
        for i in range(len(nums)):
            if nums[i] not in map:
                map[nums[i]] = 1
            else:
                map[nums[i]] = map[nums[i]] + 1
        
        # sort map by value!
        sorted_map = sorted(map.items(), key=lambda x:x[1], reverse=True)

        i = 0
        while k>0:
            res.append(sorted_map[i][0])
            k = k - 1
            i = i + 1
        
        return res
