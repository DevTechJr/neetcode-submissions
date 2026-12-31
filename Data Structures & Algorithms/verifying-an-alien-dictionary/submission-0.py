class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:

        # Map each character to its alien alphabet position
        rank = {}
        for i, char in enumerate(order):
            rank[char] = i

        # Compare adjacent words
        for i in range(len(words) - 1):
            w1 = words[i]
            w2 = words[i + 1]

            # Compare character by character
            for j in range(min(len(w1), len(w2))):

                if w1[j] != w2[j]:
                    if rank[w1[j]] > rank[w2[j]]:
                        return False

                    # First differing character determines order
                    break

            else:
                # No differing characters found.
                # Shorter word must come first.
                if len(w1) > len(w2):
                    return False

        return True