"""
Merge Sorted array (88)
problem: You are given two integer arrays nums1 and nums2, sorted in
non-decreasing order, and two integers m and n,  represnting the number of
elements in nums1 and nums2 respectively. Merge nums2 into nums1 so that the
merged array is sorted in non-decreasing order. nums1 has length m + n with the last n elements  set to 0.

examples
Input: nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3 → Output: [1,2,2,3,5,6]
Input: nums1 = [1], m = 1, nums2 = [], n = 0 → Output: [1]
Input: nums1 = [0], m = 0, nums2 = [1], n = 1 → Output: [1]
"""

def merge_sorted_array(nums1: list[int], nums2: list[int])
