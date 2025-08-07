
class Solution:


    def calculate(self, s: str) -> int:
        s = s.replace(' ', '')
        i = 0
        result = 0
        sign = 1
        stack = []

        while i < len(s):
            if s[i].isdigit():
                # Parse multi-digit number
                num = 0
                while i < len(s) and s[i].isdigit():
                    num = num * 10 + int(s[i])
                    i += 1
                result += sign * num
                continue  # Skip the increment at the end of the loop
            elif s[i] == '+':
                sign = 1
            elif s[i] == '-':
                sign = -1
            elif s[i] == '(':
                # Save current result and sign to stack
                stack.append(result)
                stack.append(sign)
                # Reset for calculation inside parentheses
                result = 0
                sign = 1
            elif s[i] == ')':
                # Get the sign before this parenthesis
                prev_sign = stack.pop()
                # Get the result before this parenthesis
                prev_result = stack.pop()
                # Update result with the value inside parentheses
                result = prev_result + prev_sign * result

            i += 1

        return result


    def find_closing_parenthesis(self, s: str, start: int) -> int:
        """
        Find the index of the closing parenthesis that matches the opening parenthesis at index 'start'.
        """
        stack = 1  # Start with 1 because we're already inside a parenthesis
        for i in range(start, len(s)):
            if s[i] == '(':
                stack += 1
            elif s[i] == ')':
                stack -= 1
                if stack == 0:
                    return i
        return -1

if __name__ == '__main__':

    s = " 2-1 + 2 "
    print(Solution().calculate(s))  # Output: 3
    s = "(1+(4+5+2)-3)+(6+8)"
    print(Solution().calculate(s))  # Output: 23
    s = "-(3 + (4 - 5))"
    print(Solution().calculate(s))  # Output: -2
    s="2147483647"
    print(Solution().calculate(s))  # Output: 2147483647
    s = "1 + 1"
    print(Solution().calculate(s))  # Output: 2
    s= "1-(     -2)"
    print(Solution().calculate(s))  # Output: 3
