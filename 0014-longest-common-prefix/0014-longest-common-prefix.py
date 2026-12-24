class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        strs.sort()
        
        ans = ""

        f_word = strs[0]
        l_word = strs[len(strs) - 1]

        for i in range(len(f_word)):
            if f_word[i] == l_word[i]:
                ans += f_word[i]
            else:
                break

        return ans