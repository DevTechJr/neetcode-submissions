class Solution:
    def validPalindrome(self, s: str) -> bool:
        def check(snippet):
            if snippet == snippet[::-1]:
                return True
            else:
                return False
        for ind in range(len(s)):
            if check(s[:ind] + s[ind+1:]):
                return True
        return False
