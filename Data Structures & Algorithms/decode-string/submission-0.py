class Solution:
    def decodeString(self, s: str) -> str:

        """"
        There will be an inside out solution, first target first brakcers
        then based on the numbers, add that multiplication of the character
        and repeat it until every bracket is done!
        Stack?
        2
        [
        a
        3
        [
        b
        ]
        ]
        c

        Stack solution:
        """

        stack = []

        for i in range(len(s)):
            if s[i] != "]":
                stack.append(s[i])
            else:
                substr = ""
                while stack[-1] != "[":
                    substr = stack.pop() + substr
                stack.pop()     

                k = ""
                while stack and stack[-1].isdigit():
                    k = stack.pop() + k
                stack.append(int(k) * substr)

        return "".join(stack)   
