class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxval = 10**5

        first,second = 0,0

        for val in nums:
            temp = abs(val)

            if temp > first:
                second = first
                first = temp
            elif temp > second:
                second = temp
        
        return first*second*maxval
