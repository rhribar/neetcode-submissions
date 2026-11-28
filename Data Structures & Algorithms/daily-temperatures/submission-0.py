class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        waiting = []

        for current_day, current_temperature in enumerate(temperatures):
            while waiting and current_temperature > temperatures[waiting[-1]]:
                previous_day = waiting.pop()
                result[previous_day] = current_day - previous_day

            waiting.append(current_day)

        return result