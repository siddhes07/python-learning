class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        i = len(s) - 1

        # skip trailing spaces
        while i >= 0 and s[i] == " ":
            i -= 1

        # count characters of the last word
        length = 0
        while i >= 0 and s[i] != " ":
            length += 1
            i -= 1

        return length


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ("Hello World", 5),
        ("   fly me   to   the moon  ", 4),
        ("luffy is still joyboy", 6),
        ("a", 1),
    ]
    for s, expected in tests:
        result = sol.lengthOfLastWord(s)
        print(f"{s!r} -> {result} (expected {expected})", "OK" if result == expected else "FAIL")