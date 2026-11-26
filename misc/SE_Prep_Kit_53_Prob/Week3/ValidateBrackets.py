"""
Validate Properly Nested Brackets
Given a string, check if all brackets ('()', '{}', '[]') are properly matched and nested. Return 1 if valid, otherwise return 0.

Example

Input

code_snippet = if (a[0] > b[1]) { doSomething(); }
Output

1
Explanation

All brackets are properly matched: '(' with ')', '[' with ']', and '{' with '}'. No mismatches or improper nesting.
Input Format

The function takes a single parameter, code_snippet, which is a STRING.
Constraints

0 <= code_snippet.length <= 1000
code_snippet consists of printable ASCII characters (character codes 32 to 126 inclusive)
code_snippet may contain any combination of '(', ')', '{', '}', '[', ']', letters, digits, symbols, and whitespace
code_snippet may be empty
Output Format

The function returns a BOOLEAN value, 1 for True and 0 for False.
Sample Input 0

int x = 42; // no brackets here
Sample Output 0

1
Sample Input 1

() {} []
Sample Output 1

1
"""

from re import S


def areBracketsProperlyMatched(code_snippet: str) -> int:
    #1. Read the string from each character. 
    # 2. create the counter for each bracker - { } [ ] ( )
    # 3. End of string validate the counter and return result. 
    
    stack: list = [] 
    valid_input_list: list = ["{", "[", "("]
    valid_list = ["{", "[", "(", "}", "]", ")"]
    for i in code_snippet: 
        if i in valid_list:
            if i in valid_input_list:
                stack.append(i)
                continue
            elif i == "}" and len(stack) != 0: 
                if stack[-1] == "{":
                    stack.pop()
                    continue
            elif i == "]" and len(stack) != 0:
                if stack[-1] == "[":
                    stack.pop()
                    continue
            elif i == ")" and len(stack) != 0: 
                if stack[-1] == "(":
                    stack.pop()
                    continue
            else:
                return 0
        else:
            continue
    
    if len(stack) == 0:
        return 1
    else:
        return 0
    
    
    # Edge case, " [ { ] } " is this correct nesting?  
    # { [ ] }
    
    # curly_bracket_counter: int = 0
    # square_bracket_counter: int = 0
    # round_bracket_counter: int = 0
    # most_recently_opened
    
    # for i in code_snippet:
    #     if i == "{":
    #         curly_bracket_counter+=1
    #         continue
    #     if i == "[":
    #         square_bracket_counter+=1
    #         continue
    #     if i == "(":
    #         round_bracket_counter+=1
    #         continue
    #     if i == "}":
    #         if square_bracket_counter > 0 or round_bracket_counter > 0:
    #             return 0
    #         curly_bracket_counter-=1
    #         continue
    #     if i == "]":
    #         if curly_bracket_counter > 0 or round_bracket_counter > 0:
    #             return 0
    #         square_bracket_counter-=1
    #         continue
    #     if i == ")":
    #         if curly_bracket_counter > 0 or square_bracket_counter > 0:
    #             return 0
    #         round_bracket_counter-=1
    #         continue
    
    # if curly_bracket_counter == 0 and square_bracket_counter == 0 and round_bracket_counter == 0:
    #     return 1
    # else:
    #     return 0
    

if __name__ == "__main__":
    inptStr : str = input().strip()
    result = areBracketsProperlyMatched(inptStr)
    print(result)
    