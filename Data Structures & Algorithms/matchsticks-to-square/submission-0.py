class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:

        total = sum(matchsticks)

        if total % 4 != 0:
            return False

        target = total // 4

        if max(matchsticks) > target:
            return False

        # Try larger matchsticks first
        matchsticks.sort(reverse=True)

        sides = [0, 0, 0, 0]

        def backtrack(index):

            # All matchsticks have been assigned
            if index == len(matchsticks):
                return all(side == target for side in sides)

            stick = matchsticks[index]

            for i in range(4):

                # Can't exceed target length
                if sides[i] + stick > target:
                    continue

                # Choose
                sides[i] += stick

                # Explore
                if backtrack(index + 1):
                    return True

                # Undo
                sides[i] -= stick

            return False

        return backtrack(0)