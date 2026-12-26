class Solution:
    mod = 10 ** 9 + 7
    def calculate_power(self, x, n):
        if n == 1:
            return x
        if n == 0:
            return 1
        half = n // 2
        odd = x if n - half * 2 == 1 else 1
        s = self.calculate_power(x, half)
        return odd * s * s % Solution.mod


    def countGoodNumbers(self, n: int) -> int:
        evens = (n + 1) >> 1
        odds = n - evens
        rest = 5 if evens - odds else 1
        out = self.calculate_power(20, odds)
        return (out * rest) % Solution.mod


        


        
