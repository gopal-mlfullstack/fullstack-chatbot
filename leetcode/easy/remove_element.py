"""
Remove Element(27)
Problem: Given  an integer array nums and an integer val, remove
all occurrences of val in-place. The order of the elements may be changed.
Return the number of elements remaining after removal.

examples:
Input: nums = [3,2,2,3], val = 3 → Output: 2, nums = [2,2,_,_]
Input: nums = [0,1,2,2,3,0,4,2], val = 2 → Output: 5, nums = [0,1,4,0,3,_,_,_]
Input: nums = [1], val = 1 → Output: 0
"""

def remove_element(nums: list[int], val: int) -> int:
    """Remove all occurrence of val, return number of remaining elements."""
    i = 0
    for j in range(len(nums)):
        if nums[j] != val:
            nums[i] = nums[j]
            i += 1
    return i
print(remove_element([3, 2, 2, 3], 3))
print(remove_element([0, 1, 2, 2, 3, 0, 4, 2], 2))
