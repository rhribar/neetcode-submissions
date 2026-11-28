class Solution:
    def calPoints(self, operations: List[str]) -> int:
        temp_stack = []

        result = 0

        for operation in operations:
            if operation == "D":
                doubled_prev = temp_stack[-1] * 2
                temp_stack.append(doubled_prev)
            elif operation == "+":
                sum_both = temp_stack[-1] + temp_stack[-2]
                temp_stack.append(sum_both)
            elif operation == "C":
                temp_stack.pop()
            else:
                temp_stack.append(int(operation))


        for score in temp_stack:
            # print(score, int(score).isdigit())
            result += score

        return result

