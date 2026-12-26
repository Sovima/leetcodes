class Solution:
    def calculate_pow(self, x, n):
        if n == 1:
            return x
        elif n == 0:
            return 1
        else:
            half = n // 2
            r = n - half * 2 
            s = self.calculate_pow(x, half)
            return s * s * (x if r else 1)


    def myPow(self, x: float, n: int) -> float:
        pos_n = -1 * n if n < 0 else n
        p = self.calculate_pow(x, pos_n)
        
        if n < 0: 
            return 1/p
        else: 
            return p

        
