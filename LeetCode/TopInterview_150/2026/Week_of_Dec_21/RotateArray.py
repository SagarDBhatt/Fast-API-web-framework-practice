"""
Given an integer array nums, rotate the array to the right by k steps, where k is non-negative.

 

Example 1:

Input: nums = [1,2,3,4,5,6,7], k = 3
Output: [5,6,7,1,2,3,4]
Explanation:
rotate 1 steps to the right: [7,1,2,3,4,5,6]
rotate 2 steps to the right: [6,7,1,2,3,4,5]
rotate 3 steps to the right: [5,6,7,1,2,3,4]
Example 2:

Input: nums = [-1,-100,3,99], k = 2
Output: [3,99,-1,-100]
Explanation: 
rotate 1 steps to the right: [99,-1,-100,3]
rotate 2 steps to the right: [3,99,-1,-100]
 

Constraints:

1 <= nums.length <= 105
-231 <= nums[i] <= 231 - 1
0 <= k <= 105
 

Follow up:

Try to come up with as many solutions as you can. There are at least three different ways to solve this problem.
Could you do it in-place with O(1) extra space?
"""

class SolutionRotateArray:
    def rotate(self, nums: list[int], k: int) -> None:
        
        ## Rather than moving each element 1 time. Move element to directly k location. 
        # k is less so just move one time: 
        if k > len(nums):
            k = k % len(nums)
        
        # copy of the array to preserve the original element. 
        copiedNums = nums.copy()
            
        for i in range(0, len(nums)):
            currentElem = copiedNums[i]
            if i+k < len(nums) - 1:
                nums[i+k] = currentElem
            else:
                nums[(i+k) - len(nums)] = currentElem
            
        
        
        
        ## Below solution pass 9 out of 695 test cases. Time limit exceeds error. Find alternative solution. 
        
        # Loop through K
        # for i in range(0,k):
        #     # find the last element and put in placeholder element
        #     pl = nums[len(nums)-1]
        #     # shift each element to right: 
        #     for i in range(len(nums)-1):
        #         if i == 0:
        #             replacment = nums[i]
        #         current_val = nums[i+1]
        #         nums[i+1] = replacment
        #         replacment = current_val
                
        #     # END OF LOOP - Replace last element with first element. 
        #     nums[0] = pl
            
 

if __name__ == "__main__":
    obj = SolutionRotateArray()
    # nums = [1,2,3,4,5,6,7]
    # k = 3
    nums = [1,2]
    k = 3
    obj.rotate(nums=nums, k=k)
    