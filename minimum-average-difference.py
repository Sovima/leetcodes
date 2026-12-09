class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        i = 0
        total = len(nums)
        if total < 2:
            return 0
        left = 0 
        right =  sum(nums)
        diff = [i, right]
        for n in nums[:]:
            right -= n
            left += n
            right_avg = 0 if total == i + 1 else right // (total - i - 1)
            d = abs( left // (i + 1) - right_avg)
            if d < diff[1]:
                diff = [i, d]
            i += 1
        return diff[0]




        
