class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # it makes sense to only replace values with -10^5 or 10^5
        # first need to find the two values with the largest absolute product
        # The third value can always be -10^5 or 10^5
        # find 2 largest values, multiply those and multiply by 10^5
        nums = [abs(i) for i in nums]
        maxes = [0, 0]
        for i in nums:
            if i > maxes[0]:
                maxes = [i, maxes[0]]
            elif i > maxes[1]:
                maxes[1] = i
        return maxes[0] * maxes[1] * 10 ** 5
        
