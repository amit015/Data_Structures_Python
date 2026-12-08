""" 977. Squares of a Sorted Array
Easy
Topics
premium lock icon
Companies
Given an integer array nums sorted in non-decreasing order, return an array of the squares of each number sorted in non-decreasing order.

 

Example 1:

Input: nums = [-4,-1,0,3,10]
Output: [0,1,9,16,100]
Explanation: After squaring, the array becomes [16,1,0,9,100].
After sorting, it becomes [0,1,9,16,100].
Example 2:

Input: nums = [-7,-3,2,3,11]
Output: [4,9,9,49,121]
 

Constraints:

1 <= nums.length <= 104
-104 <= nums[i] <= 104
nums is sorted in non-decreasing order.
 

Follow up: Squaring each element and sorting the new array is very trivial, could you find an O(n) solution using a different approach? """

def sortedSquares(nums: list[int]) -> list[int]:
    length = len(nums)
    result = [0] * length  # Initialize the result array with zeros
    left, right = 0, length - 1  # Two pointers
    pos = length - 1  # Position to fill in the result array

    while left <= right:
        left_square = nums[left] ** 2
        right_square = nums[right] ** 2

        if left_square > right_square:
            result[pos] = left_square
            left += 1
        else:
            result[pos] = right_square
            right -= 1

        pos -= 1  # Move to the next position in the result array

    return result

if __name__ == "__main__":
    nums = [-4, -1, 0, 3, 10]
    result = sortedSquares(nums)
    print(result)  # Output: [0, 1, 9, 16, 100]

    nums = [-7, -3, 2, 3, 11]
    result = sortedSquares(nums)
    print(result)  # Output: [4, 9, 9, 49, 121]

    nums = [-5, -3, -2, -1]
    result = sortedSquares(nums)
    print(result)  # Output: [1, 4, 9, 25]

    nums = [-3, -2, 0, 1]
    result = sortedSquares(nums)
    print(result)  # Output: [0, 1, 4, 9]



  
