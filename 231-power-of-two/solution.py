# Power of Two
# Difficulty: Easy
# Runtime: 2 ms
# Memory: 19.1 MB
# https://leetcode.com/problems/power-of-two/

class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        for i in range(31):
            if 2**i == n:
                return True
        return False
      
        
        
        
