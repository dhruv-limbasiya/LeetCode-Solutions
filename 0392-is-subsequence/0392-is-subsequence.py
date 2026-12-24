class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        ans = ""
        j = 0

        for i in range(len(t)):
            if j < len(s) and s[j] == t[i]:
                ans += s[j]
                j += 1

        return len(ans) == len(s)