class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for asteriod in asteroids:
            asteriod_alive = True

            while asteriod_alive and stack and stack[-1] > 0 and asteriod < 0:
                if stack[-1] < abs(asteriod):
                    stack.pop()
                elif stack[-1] == abs(asteriod):
                    stack.pop()
                    asteriod_alive = False
                else:
                    asteriod_alive = False

            if asteriod_alive:
                stack.append(asteriod)

        return stack
                