class Solution:
    def reverseParentheses(self, s: str) -> str:
        stack = []
        pairs = [0] * len(s)
        answer = []
        for i in range(len(s)):
            if s[i] == '(':
                stack.append(i)
            elif s[i] == ")":
                j = stack.pop()
                pairs[i] = j
                pairs[j] = i
        direction = 1
        i= 0
        while i < len(s):
            if s[i] in "()":
                i = pairs[i]
                direction = -direction
            else:
                answer.append(s[i])
            
            i+=direction
        return ''.join(ch for ch in answer)
                

         
           