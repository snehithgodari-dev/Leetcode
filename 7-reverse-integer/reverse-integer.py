class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)
        rev = 0
        limit = (2**31 - 1) if sign == 1 else (2**31)

        while x:
            x, d = divmod(x, 10)
            if rev > (limit - d) // 10:
                return 0
            rev = rev * 10 + d

        return sign * rev