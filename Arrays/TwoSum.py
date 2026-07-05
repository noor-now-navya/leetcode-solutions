"""
LeetCode #1 - Two Sum

Difficulty: Easy

Problem:
Given an array of integers nums and an integer target,
return indices of the two numbers such that they add up to target.

Example:

Input:
nums = [2,7,11,15]
target = 9

Output:
[0,1]

Approach:
Use a HashMap.
Store every visited number.
For each number check whether target-number already exists.

Time Complexity : O(n)

Space Complexity : O(n)
"""

class Solution:
    def twoSum(self,nums,target):
        seen = {}

        for i, num in enumerate(nums):
            complement = target - num

            if complement in seen:
                return [seen[complement],i]

            seen[num] = i


# Testing Code
if __name__ == "__main__":

    obj = Solution()

    nums = [2,7,11,15]
    target = 9

    print(obj.twoSum(nums,target))
