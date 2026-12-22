class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        maxi = nums[0]
        c_max = nums[0]
        c_min = nums[0]

        for i in range(1,len(nums)):
            num = nums[i]

            if num < 0:
                c_max, c_min = c_min, c_max
            
            c_max = max(num, c_max * num)
            c_min = min(num, c_min * num)

            maxi = max(c_max, maxi)
        
        return maxi