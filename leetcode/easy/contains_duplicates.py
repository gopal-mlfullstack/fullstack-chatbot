"""
contains duplicates (217)
Problem: Given an integer array nums, return true if any value appears at least twice in the array ,and return
false if every element is distinct.

Examples:
Input: nums = [1,2,3,1] → Output: true
Input: nums = [1,2,3,4] → Output: false
Input: nums = [1,1,1,3,3,4,3,2,4,2] → Output: true

"""

def contains_duplicates(nums: list[int]) -> bool:
    """Return true if any value appears at least twice."""
    seen = set()
    for num in nums:
       if num in seen:
          return True
       seen.add(num)
    return False


print(contains_duplicates([1, 2, 3, 1]))
print(contains_duplicates([1, 2, 3, 4]))
