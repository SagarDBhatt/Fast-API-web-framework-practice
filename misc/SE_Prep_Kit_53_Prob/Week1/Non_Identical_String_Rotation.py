"""
Check for Non-Identical String Rotation
Given two strings s1 and s2, return 1 if s2 is a rotation of s1 but not identical to s1, otherwise return 0.

Example

Input:

s1 = abcde
s2 = cdeab
Output:

True
Explanation:

- s2 ('cdeab') is a non-trivial rotation of s1 ('abcde'). 
- If you rotate 'abcde' left by 2 positions, you get 'cdeab'. 
- Since s2 is not equal to s1 and is a rotation, the output is true.
Input Format

The first line contains the string s1, followed by s2 on the next line.
Constraints

1 <= |s1| <= 1000
1 <= |s2| <= 1000
|s1| = |s2|
s1 & s2 both consists of lowercase English letters ('a'-'z') only
Output Format

The function returns a single BOOLEAN value, 1 for True and 0 for False
Sample Input 0

a
a
Sample Output 0

0
Sample Input 1

a
b
Sample Output 1

0
"""

def isNonTrivialRotation(s1: str, s2: str) -> int:
    if s1.casefold() == s2.casefold():
        return 0
    
    if len(s1) == 1 or len(s2) == 1:
        return 0
    
    for i in range(1,len(s2)):
        s3 = s2[i:] + s2[:i]
        # print(f"s1 = {s1}, s2= {s2}, s3 = {s3}")
        if s1.casefold() == s3.casefold():
            return 1
    
    return 0
    

if __name__ == "__main__":
    s1 = input()
    s2 = input()
    
    result = isNonTrivialRotation(s1=s1, s2=s2)
    print(result)