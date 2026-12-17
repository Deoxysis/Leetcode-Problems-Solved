class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        L = [0] * len(nums)
        R = [0] * len(nums)

        #longest subarr ending at x
        prev = 10**6
        L[0] = 1
        for i in range(1,len(nums)):
            diff = nums[i] - nums[i-1]

            if prev == diff or i == 1:
                L[i] = L[i-1] + 1
            else:
                L[i] = 2

            prev = diff
        
        #longest subarr starting at x
        prev = 10**6
        R[-1] = 1
        for i in range(len(nums)-2, -1, -1):
            diff = nums[i] - nums[i+1]

            if prev == diff or i == len(nums) - 2:
                R[i] = R[i+1] + 1
            else:
                R[i] = 2
            
            prev = diff

        ans = max(max(R),max(L))
        for i in range(len(nums)):

            if i == 0:
                ans = max(ans, 1 + R[1])
            elif i == len(nums) - 1:
                ans = max(ans, 1+ L[-2])
            
            else:
                if (nums[i+1] - nums[i-1]) % 2 == 0:
                    d = (nums[i+1] - nums[i-1]) // 2

                    left_ok = (i - 2 >= 0 and nums[i - 1] - nums[i - 2] == d)
                    right_ok = (i + 2 < len(nums) and nums[i + 2] - nums[i + 1] == d)

                    if left_ok and right_ok:
                        ans = max(ans, L[i - 1] + R[i + 1] + 1)
                    elif left_ok:
                        ans = max(ans, L[i - 1] + 2)
                    elif right_ok:
                        ans = max(ans, R[i + 1] + 2)
                
                ans = max(ans, L[i-1]+1, R[i+1]+1)
        return ans




