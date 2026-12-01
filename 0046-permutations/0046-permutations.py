class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result = []
        temp = []

        def backtrack():
            if len(temp) == len(nums):
                result.append(temp.copy())
                return 


            for n in nums:
                if n in temp:
                    continue
                
                temp.append(n)

                backtrack()

                temp.pop()
        
        backtrack()
        return result