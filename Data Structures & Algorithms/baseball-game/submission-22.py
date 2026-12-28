class Solution:
    def calPoints(self, operations: List[str]) -> int:
        
        res = []

        for index, operation in enumerate(operations):
            lenR = len(res)
            if operation == "+":

                sum_res = int(res[lenR - 1]) + int(res[lenR - 2])

                res.append(sum_res)
            elif operation == "C":
                res.pop()
            elif operation == "D":
                mult_res = int(res[lenR - 1]) * 2

                res.append(mult_res)
            else:
                res.append(int(operation))

        print(res)
        return sum(res)