class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left_index = 0
        right_index = len(nums) - 1
        middle_index = (left_index + right_index) // 2

        while left_index <= right_index:
            if nums[middle_index] == target:
                return middle_index
            if nums[middle_index] <= target:
                left_index = middle_index + 1
            if target <= nums[middle_index]:
                right_index = middle_index - 1
            middle_index = (left_index + right_index) // 2

        return left_index
