class Solution:
    def findMaximumScore(self, nums: List[int]) -> int:
        # calcualte max score to get to each point in nums
        curr_ind = 0
        score = 0
        while curr_ind < len(nums) - 1:
            # find the next value that should be jumped to
            next_ind = curr_ind + 1
            while next_ind < len(nums) and nums[next_ind] <= nums[curr_ind]:
                next_ind += 1
            next_ind = min(next_ind, len(nums) - 1)

            # update the score with jumping to that index
            score += (next_ind - curr_ind) * nums[curr_ind]
            curr_ind = next_ind

        return score
        
