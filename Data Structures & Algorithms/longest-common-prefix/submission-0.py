class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        shortest = strs[0]
        min_len = len(strs[0])
        for word in strs[1:]:
            if len(word) < min_len:
                min_len = len(word)
                shortest = word
        
        prefix = ''
        for ind in range(min_len):
            result = [True if word[ind] == shortest[ind] else False for word in strs ]
            if False not in result:
                prefix += shortest[ind]
            else:
                return prefix
        print(prefix)

        return prefix