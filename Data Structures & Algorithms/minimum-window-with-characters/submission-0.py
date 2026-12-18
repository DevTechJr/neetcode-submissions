class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if len(t) > len(s):
            return ""

        countT = Counter(t)
        window = {}

        have = 0
        need = len(countT)

        res = [-1, -1]
        resLen = float("inf")

        left = 0

        for right in range(len(s)):

            # Expand window
            c = s[right]
            window[c] = window.get(c, 0) + 1

            if c in countT and window[c] == countT[c]:
                have += 1

            # Shrink window while valid
            while have == need:

                # Update minimum window
                if (right - left + 1) < resLen:
                    res = [left, right]
                    resLen = right - left + 1

                # Remove leftmost character
                c = s[left]
                window[c] -= 1

                if c in countT and window[c] < countT[c]:
                    have -= 1

                left += 1

        l, r = res

        return s[l:r + 1] if resLen != float("inf") else ""