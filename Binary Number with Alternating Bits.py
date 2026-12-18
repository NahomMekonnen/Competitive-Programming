class Solution:
    def hasAlternatingBits(self, n: int) -> bool:
        prev = -1 
        while n > 0 :
            x = n % 2 
            n //= 2 
            if prev != -1 :
                if x == prev :
                    return False
            prev = x 
        return True
