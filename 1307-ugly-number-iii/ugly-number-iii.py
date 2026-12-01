import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def uglyNumberCount(k: int, a: int, b: int, c: int) -> int:
            count_a = k // a
            count_b = k // b 
            count_c = k // c
            lcm_ab = math.lcm(a, b)
            lcm_ac = math.lcm(a, c)
            lcm_bc = math.lcm(b, c)
            lcm_abc = math.lcm(lcm_bc, a)
            count_ab = k // lcm_ab
            count_bc = k // lcm_bc
            count_ac = k // lcm_ac
            count_abc = k // lcm_abc
            return count_a + count_b + count_c + count_abc - count_ab - count_bc - count_ac 
         
        lcm_bc = math.lcm(b, c)
        right = n * math.lcm(lcm_bc, a)
        left = 0 
        while left <= right:
            mid  = (left + right) // 2
            ugly_count = uglyNumberCount(mid, a, b ,c )
            if  ugly_count == n:
                while ugly_count == n:
                    mid -= 1
                    ugly_count = uglyNumberCount(mid, a, b ,c )
                return mid + 1
            elif ugly_count < n:
                left = mid + 1
            else: 
                right = mid - 1
        print('finished looop')
        return left  
