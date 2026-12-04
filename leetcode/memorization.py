from functools import cache

class Solution:
    def isScramble(self, s1: str, s2: str) -> bool:
        @cache
        def dfs(i: int, j: int, length: int) -> bool:
            a = s1[i:i + length]
            b = s2[j:j + length]
            if a == b:
                return True
            if sorted(a) != sorted(b):  # prune: different characters
                return False

            for k in range(1, length):
                # not swapped
                if dfs(i, j, k) and dfs(i + k, j + k, length - k):
                    return True
                # swapped
                if dfs(i, j + length - k, k) and dfs(i + k, j, length - k):
                    return True
            return False

        return len(s1) == len(s2) and dfs(0, 0, len(s1))