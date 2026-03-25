# ============================================================
# LeetCode 242. Valid Anagram
# Difficulty: Easy
# ------------------------------------------------------------
# Given two strings s and t, return true if t is an anagram
# of s, and false otherwise.
#
# An anagram is a string that contains the exact same
# characters as another string, but the order of the
# characters can be different.
#
# Example 1:
#   Input:  s = "anagram", t = "nagaram"
#   Output: True
#
# Example 2:
#   Input:  s = "rat", t = "car"
#   Output: False
#
# Constraints:
#   - 1 <= s.length, t.length <= 5 * 10^4
#   - s and t consist of lowercase English letters
#
# Follow-up: What if the inputs contain Unicode characters?
#            How would you adapt your solution?
# ============================================================

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)


if __name__ == "__main__":
    sol = Solution()
    assert sol.isAnagram("anagram", "nagaram") == True
    assert sol.isAnagram("rat", "car") == False
    assert sol.isAnagram("a", "a") == True
    print("All tests passed!")

