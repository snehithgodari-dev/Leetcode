class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX, INT_MIN = 2**31 - 1, -(2**31)
        rev = 0

        while x != 0:
            q = int(x / 10)
            rem = x - q * 10
            x = q
            if rev > INT_MAX // 10 or (rev == INT_MAX // 10 and rem > 7):
                return 0
            if rev < int(INT_MIN / 10) or (rev == int(INT_MIN / 10) and rem < -8):
                return 0

            rev = rev * 10 + rem

        return rev