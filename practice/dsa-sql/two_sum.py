"""
Problem: Two Sum (LeetCode #1)
Given an array of integers nums and an integer target, return indices
of the two numbers such that they add up to target.

Approach: Brute Force (nested loops)
Time Complexity:  O(n^2)
Space Complexity: O(1)
"""


def two_sum(nums: list[int], target: int) -> list[int]:
  n = len(nums)
  for i in range(n):
    for j in range(i + 1, n):
      if nums[i] + nums[j] == target:
        return [i, j]
  return []


if __name__ == "__main__":
  sample_nums = [2, 7, 11, 15]
  sample_target = 9
  print(f"Input: nums={sample_nums}, target={sample_target}")
  print(f"Output: {two_sum(sample_nums, sample_target)}")  # [0, 1]