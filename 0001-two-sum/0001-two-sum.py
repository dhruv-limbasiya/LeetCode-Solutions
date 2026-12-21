class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        ans = {}

        for i in range(len(nums)):
            t = target - nums[i]

            if t in ans:
                return [ans[t], i]
            
            ans[nums[i]] = i
        
        return []