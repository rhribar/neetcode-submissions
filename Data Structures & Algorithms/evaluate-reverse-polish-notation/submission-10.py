class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token == "+":
                stack.append(stack.pop() + stack.pop())
            elif token == "-":
                first_el = stack.pop()
                last_el = stack.pop()

                stack.append(last_el - first_el)
            elif token == "*":
                stack.append(stack.pop() * stack.pop())
            elif token == "/":
                first_el = stack.pop()
                last_el = stack.pop()

                stack.append(int(last_el / first_el))
            else:
                stack.append(int(token))
        
        return stack.pop()