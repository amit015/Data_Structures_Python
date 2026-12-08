def moveZeroes(nums: list[int]) -> None:
    """
    Move all zeros in the list to the end while maintaining the order of non-zero elements.
    This function modifies the list in-place and does not return anything.
    """
    if not nums:
        raise ValueError("Input list cannot be empty")
    
    slow = 0  # Pointer for the position of the next non-zero element
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]  # Swap non-zero element to the 'slow' position
            slow += 1

if __name__ == "__main__":
    #nums = [0, 0, 0, 3, 1, 2, 0, 0, 12]
    nums = [1,2, 0, 0, 3, 4]
    #moveZeroes([])  # This will raise a ValueError
    moveZeroes(nums)
    print(nums)  # Output: [1, 2, 3, 4, 0, 0]
    #print(nums)  # Output: [3, 1, 2, 12, 0, 0, 0, 0, 0]