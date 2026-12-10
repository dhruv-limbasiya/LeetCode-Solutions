class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        current = 0 

        for i in range(k):
            current += nums[i]

        maxi = current

        for i in range(1, len(nums)-k+1):
            current = current - nums[i-1] + nums[i+k-1]

            if current > maxi:
                maxi = current
        
        return maxi / k
