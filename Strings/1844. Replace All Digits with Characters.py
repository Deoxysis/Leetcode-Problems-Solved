class Solution:
    def replaceDigits(self, s: str) -> str:
        
        def shift(c: str, x: str) -> str:
            return chr(ord(c) + int(x))

        ans = list()
        for i in range(len(s)):
            if i%2 != 0:
                ans.append(shift(s[i-1], s[i]))
            else:
                ans.append(s[i])

        return "".join(ans)
        
