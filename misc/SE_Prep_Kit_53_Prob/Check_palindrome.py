"""
Check Palindrome by Filtering Non-Letters
Given a string containing letters, digits, and symbols, determine if it reads the same forwards and backwards when considering only alphabetic characters (case-insensitive).

Example

Input

code = A1b2B!a
Output

1
Explanation

- Step 1: Extract only letters → ['A','b','B','a'] 
- Step 2: Convert to lowercase → ['a','b','b','a'] 
- Step 3: Compare sequence forward and backward: 'abba' == 'abba' → true
Input Format

A string code containing letters (A–Z, a–z), digits (0–9), and symbols
Constraints

0 <= code.length <= 1000
For all 0 <= i < code.length: 33 <= ASCII(code[i]) <= 126
code contains only printable ASCII characters (letters, digits, symbols)
Output Format

Return a boolean value: 1 if true & 0 if false.
Sample Input 0

Z
Sample Output 0

1
Sample Input 1

abc123cba
Sample Output 1

1
"""

from unittest import result


def isAlphabeticPalindrome(code:str) -> int:
    
    listofchars = [i.lower() for i in code if i.isalpha()]
    print(listofchars)
    
    reverse = listofchars[::-1]
    print(reverse)
    
    return 1 if listofchars == reverse else 0
    
    # if len(code) == 1:
    #     return 1
    
    # listOfChars: list[str] = []
    # #1. Remove non-alphabetic characters and convert into lower case. 
    # for i in code:
    #     if i.isalpha():
    #         listOfChars.append(i.lower())
    
    # print(listOfChars)
    
    # # If odd number of characters then return 0 (Not a palindrome).
    # if len(listOfChars) == 1:
    #     return 1
    
    # #2. Check for palindrome:
    # for i in range(0, int(len(listOfChars)/2)):
    #     print(f"char - {listOfChars[i]} and reverse list char {listOfChars[len(listOfChars)-i-1]} and index {i}")
    #     if listOfChars[i] != listOfChars[len(listOfChars)-i-1]:
    #         return 0
    
    # return 1
    
    
if __name__ == "__main__":
    inputStr = input("Enter Input String = ")
    result = isAlphabeticPalindrome(inputStr)
    print(result)
    
    

