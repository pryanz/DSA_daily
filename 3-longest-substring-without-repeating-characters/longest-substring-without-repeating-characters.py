class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        exist = [0]*128
        i = 0
        j = 0
        ans = 0
        n = len(s)
        while j < n:
            pos = ord(s[j])
            exist[pos] += 1
            while exist[pos] > 1:
                exist[ord(s[i])] -= 1
                i += 1
            ans = max(ans, j - i + 1)
            j += 1
        
        return ans