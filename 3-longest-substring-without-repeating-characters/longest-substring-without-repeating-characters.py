class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        exists = [0]*128
        i = 0
        j = 0
        ans = 0
        n = len(s)
        while j < n:
            pos = ord(s[j])
            exists[pos] += 1
            while exists[pos] > 1:
                exists[ord(s[i])] -= 1
                i += 1
            ans = max(ans, j - i + 1)
            j += 1
        return ans