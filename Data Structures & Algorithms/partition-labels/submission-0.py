class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        char_map = {}
        results = []

        for ind in range(len(s)):
            curr = char_map.get(s[ind], 0)
            char_map[s[ind]] = ind
        
        size = 0
        end = 0
        for ind in range(len(s)):
            letter = s[ind]
            curr_end = char_map[s[ind]]
            end = max(end, curr_end)
            size += 1
            if ind == end:
                results.append(size)
                size = 0

        return results