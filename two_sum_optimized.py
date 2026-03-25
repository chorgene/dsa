"""
LeetCode Problem #1: Two Sum

Given an array of integers nums and an integer target, return the indices of the two numbers
that add up to the target.

You may assume that each input has exactly one solution, and you cannot use the same element twice.

You can return the answer in any order.

Example 1:
Input: nums = [2,7,11,15], target = 9
Output: [0,1]
Explanation: nums[0] + nums[1] == 9, so we return [0, 1].

Example 2:
Input: nums = [3,2,4], target = 6
Output: [1,2]
Explanation: nums[1] + nums[2] == 6, so we return [1, 2].

Example 3:
Input: nums = [3,3], target = 6
Output: [0,1]
Explanation: nums[0] + nums[1] == 6, so we return [0, 1].

Constraints:
- 2 <= nums.length <= 10^4
- -10^9 <= nums[i] <= 10^9
- -10^9 <= target <= 10^9
- Only one valid answer exists.
"""


def twoSum(nums, target):
    """
    Find the indices of two numbers that add up to the target.

    Args:
        nums: List of integers
        target: Target sum

    Returns:
        List of two indices
    """
    # We can optimize this with a hash map
    # Calculate the complement and then store it in the hash map along with the indices, in subsequent comparisions
    # if we compute a number that we need to reach the target, we can check the hash map if we've seen that number before
    # if seen before return true
    # hash map provide O(1) time complexity for fast lookups
    # one pass, so one for loop

    seen = {}

    for i in range(len(nums)):
        complement = target - nums[i]
        print(f"Complement = {complement}")
        if complement in seen:
            print(f"I see the complement")
            print(f"Here are the 2 indices {i, seen[complement]}")
            return [seen[complement], i]
        seen[nums[i]] = i
        print(f"I do not see {nums[i]} in the seen dict, I have added it")

# Test cases
if __name__ == "__main__":
    # Test case 1
    assert twoSum([2, 7, 11, 15], 9) == [0, 1]

    # Test case 2
    assert twoSum([3, 2, 4], 6) == [1, 2]

    # Test case 3
    assert twoSum([3, 3], 6) == [0, 1]

    print("All test cases passed!")
