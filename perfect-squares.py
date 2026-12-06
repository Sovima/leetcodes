class Solution:
    def numSquares(self, n: int) -> int:
        counts = [n for i in range(n + 1)]
        counts[0] = 0
        counts[1] = 1

        for i in range(2, n + 1):
            # get all perfect squares less than n:
            sqrt_i = math.floor(math.sqrt(i)) + 1
            for j in range(1, sqrt_i):
                # remove the square:
                j_sq = j ** 2
                if j_sq == i: 
                    counts[i] = 1
                    break
                else:
                    counts[i] = min(counts[i], counts[i - j_sq] + 1)
        
        return counts[n]

                



        
