class Solution:
    def lenLongestFibSubseq(self, arr: list[int]) -> int:
        s = set(arr)
        best = 0
        for i in range(len(arr)):
            for j in range(i + 1, len(arr)):
                a, b, length = arr[i], arr[j], 2
                while a + b in s:
                    a, b, length = b, a + b, length + 1
                if length > best:
                    best = length
        return best if best >= 3 else 0