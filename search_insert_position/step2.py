class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left_index = 0
        right_index = len(nums) - 1
        middle_index = (left_index + right_index) // 2

        while left_index <= right_index:
            if nums[middle_index] <= target:
                left_index = middle_index + 1
            if target <= nums[middle_index]:
                right_index = middle_index - 1
            middle_index = (left_index + right_index) // 2

        if left_index == right_index + 1: # left_indexとright_indexが隣り合って止まった時（targetが見つからなかった）
            if nums[middle_index] < target:
                return left_index
            else:
                return right_index + 1 # 後から気が付きました。これってつまりleft
        else: # left_index == left_index + 2の時、その真ん中がmiddle_index(==targetのいるインデックス)
            return middle_index

