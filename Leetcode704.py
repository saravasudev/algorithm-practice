# Leetcode 704: Binary Search 

# Gievn an array of integers nums which is sorted in ascending order, 
# and an integer target, write a function to search target in nums.
# If target exists, return its index. Otherwise, return -1 

# You must write an algorithm with O(log n) runtime complexity 

# Example 1
#       Input: nums = [-1, 0, 3, 5, 9, 12], target = 9 
#       Output: 4
#       Explanation: 9 exists in nums and its index is 4 

# Example 2
#       Input: nums = [-1, 0, 3, 5, 9, 12], target = 2
#       Output: -1 
#       Explanation: 2 does not exist in nums so return -1 

def search(nums: list[int], target: int) -> int:
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        l = 0 
        u = len(nums) - 1

        while l <= u:
            mid = (l + u) // 2

            if nums[mid] == target:
                  return mid
            elif nums[mid] < target: # only keeps right side 
                  l = mid + 1 # mid val too small, target is after it 
                  #moving l to mid + 1 throws away mid and everything to its left.
            else: 
                  u = mid - 1 # opposite

        return - 1 

        