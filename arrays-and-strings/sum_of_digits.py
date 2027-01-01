"""
You get a non-negative integer n. 
Return the sum of its decimal digits. For example, 
the digits of 482 are 4, 8 and 2, so the answer is 14.
"""
n = 9045

def sumOfDigits(n):
    res = 0
    while n != 0:
        r = n % 10
        n = n // 10
        res += r
    return res
print(sumOfDigits(n))
