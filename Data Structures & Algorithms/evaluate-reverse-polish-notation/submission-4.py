class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        res = []

        for token in tokens:
            if token == "+":
                sum_two = res.pop() + res.pop()

                res.append(sum_two)
            elif token == "-":
                last_el = res.pop()
                prev_el = res.pop()
                delta_two = prev_el - last_el

                res.append(delta_two)
            elif token == "*":
                sum_mult = res.pop() * res.pop()

                res.append(sum_mult)
            elif token == "/":
                last_el = res.pop()
                prev_el = res.pop()

                sum_div = int(prev_el / last_el)


                res.append(sum_div)
            else:
                res.append(int(token))

        return res[0]