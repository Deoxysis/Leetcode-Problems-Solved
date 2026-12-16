class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        if len(nums) == 1: return 1
        pref = [0]* len(nums)

        prev = -10**9-1
        seen = 0
        for i in range(len(nums)):
            curr = nums[i]
            if prev > curr: #ascending order breaks
                seen = 1
                pref[i] = seen

            else:
                seen += 1
                pref[i] = seen
            prev = curr
        
        #max len arr starting at x
        suff = [0]* len(nums)
        nextv = 10**9 + 1
        seen = 0
        for i in range(len(nums)-1, -1, -1):
            curr = nums[i]
            if nextv < curr:
                seen = 1
                suff[i] = seen

            else:
                seen += 1
                suff[i] = seen
            nextv = curr

        ans = max(max(pref), max(suff))

        for i in range(len(nums)):
            if i == 0:
                ans = max(ans, suff[i+1] + 1)
            elif i == len(nums)-1:
                ans = max(ans, pref[i-1]+ 1)

            else:
                if nums[i-1] <= nums[i+1]:
                    ans = max(ans, pref[i-1]+suff[i+1]+1)
                else:
                    ans = max(ans, pref[i-1]+1, suff[i+1]+1)

        
        return ans

