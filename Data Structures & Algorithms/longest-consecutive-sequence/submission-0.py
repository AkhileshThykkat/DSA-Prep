class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        best = 1

        s = set(nums)

        for x in s:
            if x-1 not in s:
                curr = x
                l = 1
                while curr+1 in s:
                    curr+=1
                    l+=1
                best= max(l,best)
        return best