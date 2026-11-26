"""
Target Index Search
Given a sorted array of distinct integers and a target value, return the index of the target or -1 if not found.

Example 1

Input:

nums = [1, 2, 3, 4, 5]
target = 3
Output:

2
Explanation:

Initialize low = 0, high = 4. Compute mid = (0 + 4) // 2 = 2. nums[2] = 3 matches target, so return 2.

Example 2

Input:

nums = [2, 4, 6, 8, 10, 12, 14, 16]
target = 16
Output:

7
Explanation:

Start with low = 0, high = 7. mid = (0 + 7) // 2 = 3, nums[3] = 8 < 16, so set low = 4.
Now mid = (4 + 7) // 2 = 5, nums[5] = 12 < 16, so low = 6.
Next mid = (6 + 7) // 2 = 6, nums[6] = 14 < 16, so low = 7.
Finally mid = (7 + 7) // 2 = 7, nums[7] = 16 equals target, return 7.
Input Format

The function receives two parameters:

nums (INTEGER_ARRAY): a sorted array of distinct integers in strictly increasing order. Its length n satisfies 0 ≤ n ≤ 10^6 and each element satisfies -10^9 ≤ nums[i] ≤ 10^9.
target (INTEGER): the integer value to search for in nums, satisfying -10^9 ≤ target ≤ 10^9.
Constraints

0 <= nums.length <= 10^6
-10^9 <= nums[i] <= 10^9 for each valid i
For all 0 <= i < nums.length - 1, nums[i] < nums[i + 1] (strictly increasing order)
-10^9 <= target <= 10^9
Output Format

Return a single INTEGER: the 0-based index of target in nums if it exists; otherwise return -1.

Sample Input 0

0
5
Sample Output 0

-1
Sample Input 1

1
10
10
Sample Output 1

0
"""
from sqlalchemy import false, true


def binarySearch(nums: list[int], target: int) -> int:
    # Example of binary search. 
    # 1. Sort the arrays in ascending order.
    # 2. find the middle indexed element, if greater than target then changed the highest to middle indexed element. Else changed lowerst to middle indexed element.
    
    
    # 3. edge cases. 
    if len(nums) == 0:
        return -1 
    if len(nums) == 1 and target != nums[0]: 
        return -1
    if target == nums[0]:
        return 0
    
    #1. sort the list
    sorted_list = sorted(nums, key= lambda i: i)
    # print(f"Sorted list - {sorted_list}")
    
    #2. low and high:
    low_index = 0
    high_index = len(sorted_list) - 1
    
    while low_index <= high_index:
        if low_index > high_index or high_index < low_index:
            return -1
        if low_index == high_index and sorted_list[low_index] != target:
            return -1
        if sorted_list[(low_index+high_index)//2] == target:
            return (low_index+high_index)//2
        elif sorted_list[(low_index+high_index)//2] < target:
            low_index = (low_index+high_index)//2+1
            continue
        else:
            high_index = (low_index+high_index)//2
            continue
        
    

if __name__ == "__main__":
    num_count = int(input().strip())
    numList = [int(input().strip()) for i in range(0,num_count)]
    target = int(input().strip())
    result = binarySearch(nums=numList, target=target)
    print(result)