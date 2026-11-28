class Solution:
    def calPoints(self, operations: List[str]) -> int:
        temp_stack = []

        result = 0

        for operation in operations:
            if operation.removeprefix('-').isnumeric(): 
                print(operation)
                temp_stack.append(int(operation))
            elif operation == "D":
                if len(temp_stack) > 0:
                    doubled_prev = temp_stack[-1] * 2
                    print(temp_stack[-1], doubled_prev)
                    temp_stack.append(doubled_prev)
            elif operation == "+":
                if len(temp_stack) > 1:
                    sum_both = temp_stack[-1] + temp_stack[-2]
                    temp_stack.append(sum_both)
            elif operation == "C":
                if len(temp_stack) > 0:
                    temp_stack.pop()

        print(temp_stack)

        for score in temp_stack:
            # print(score, int(score).isdigit())
            result += score

        return result

