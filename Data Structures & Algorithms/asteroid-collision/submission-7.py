class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for asteroid in asteroids:
            asteroid_alive = True

            while (
                asteroid_alive
                and stack
                and stack[-1] > 0
                and asteroid < 0
            ):
                if stack[-1] < abs(asteroid):
                    stack.pop()
                elif stack[-1] == abs(asteroid):
                    stack.pop()
                    asteroid_alive = False
                else:
                    asteroid_alive = False

            if asteroid_alive:
                stack.append(asteroid)

        return stack
