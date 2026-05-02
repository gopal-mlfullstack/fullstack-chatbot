"""
Problem: Given a sorted integer array nums (non-decreasing), remove the duplicates in-place such that each unique element appears only once.
The relative order of the elements should be kept same. Return the number of unique elements(k).

Examples:

Input: nums = [1,1,2] → Output: 2, nums = [1,2,_]
Input: nums = [0,0,1,1,1,2,2,3,3,4] → Output: 5, nums = [0,1,2,3,4,_,_,_,_,_]
Input: nums = [1,1,1] → Output: 1, nums = [1,_,_]
"""

def remove_duplucates_sorted_array(nums: list[int]) -> int:
    """Return the lenght of unique elements"""
    i = 0
    for j in range(1, len(nums)):
        if nums[i] != nums[j]:
            i += 1
            nums[i] = nums[j]
    return i + 1



print(remove_duplucates_sorted_array([1, 1, 2]))
print(remove_duplucates_sorted_array([0, 0, 1, 1, 1, 2, 2, 3, 3, 4]))
