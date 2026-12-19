class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        w1 = 0
        w2 = 0
        result = ""
        for ind in range(max(len(word1), len(word2))):
            # w1
            if ind < len(word1):
                result += word1[ind]
            # w2
            if ind < len(word2):
                result += word2[ind]
        return result