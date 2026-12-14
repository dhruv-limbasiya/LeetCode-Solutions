class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        freq = {}

        for i in strs:
            temp = "".join(sorted(i))
            
            if temp not in freq:
                freq[temp] = []

            
            freq[temp].append(i)
        
        return list(freq.values())