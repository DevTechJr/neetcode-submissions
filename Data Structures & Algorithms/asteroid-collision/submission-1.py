class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:

        stack = []

        for ast in asteroids:

            alive = True
            while alive and ast < 0 and stack and stack[-1] > 0:
                if abs(stack[-1]) > abs(ast):
                    alive = False
                elif stack[-1] == abs(ast):
                    stack.pop()
                    alive = False
                else:
                    stack.pop()

            if alive:
                stack.append(ast)
        return stack