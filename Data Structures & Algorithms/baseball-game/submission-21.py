class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score = 0
        res = []

        for index, op in enumerate(operations):
            if op == "+":
                res.append(res[-1] + res[-2])
            elif op == "C":
                res.pop()
            elif op == "D":
                res.append(res[-1] * 2)
            else:
                res.append(int(op))

        return sum(res)

