class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        trusts = {}
        trusted_by = {}

        for a, b in trust:
            trusts.setdefault(a, []).append(b)
            trusted_by[b] = trusted_by.get(b, 0) + 1

        for person in range(1, n + 1):

            # Judge trusts nobody and everyone else trusts them
            if person not in trusts and trusted_by.get(person, 0) == n - 1:
                return person

        return -1