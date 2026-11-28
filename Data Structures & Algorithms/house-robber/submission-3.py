class Solution:
    def rob(self, houses: list[int]) -> int:
        best_two_houses_ago = 0
        best_one_house_ago = 0

        for current_house in houses:
            rob_current = best_two_houses_ago + current_house
            skip_current = best_one_house_ago

            current_best = max(rob_current, skip_current)

            best_two_houses_ago = best_one_house_ago
            best_one_house_ago = current_best

        return best_one_house_ago