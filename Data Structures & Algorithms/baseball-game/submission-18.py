class Solution:
    def calPoints(self, operations: List[str]) -> int:
        scores = []

        for operation in operations:
            if operation == "D":
                doubled_score = scores[-1] * 2
                scores.append(doubled_score)

            elif operation == "+":
                combined_score = scores[-1] + scores[-2]
                scores.append(combined_score)

            elif operation == "C":
                scores.pop()

            else:
                scores.append(int(operation))

        return sum(scores)