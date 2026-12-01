class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        if (n == 1):
            return min(a, b, c)
        ab = a * b
        ac = a * c
        bc = b * c

        abc = a * b * c

        max_num = min(a, b, c) * n

        def ugly_number_count(k):
            bc = (c * b // math.gcd(c,b))
            return k // a + k // b + k // c - k//(a * b // math.gcd(a,b)) - k//( a * c // math.gcd(a,c)) -  k//bc + k//(a * bc // math.gcd(a, bc))
        
        # run binary search between 1 and max_num to find the right number
        start = 1
        end = max_num
        while start < end:
            if start + 1 == end:
                return end if ugly_number_count(end) == n else start
            mid = (end + start) // 2 
            count = ugly_number_count(mid)
            # print("The count here is " + str(count))
            if count != n:
                # update start or update end
                start = start if count > n else mid
                end = end if count < n else mid
            else:
                # Always update the end until we find the first n
                if mid - 1 == start:
                    return mid
                else: end = mid
        return mid

        
