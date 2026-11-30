class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        L = 0
        maxLength = 0

        for R in range(0,len(s)):
            while (s[R] in window): 
                window.remove(s[L])
                L+=1
            window.add(s[R])
            maxLength = max((R-L)+1, maxLength)

        return maxLength