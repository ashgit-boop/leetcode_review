class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        # にぶたんをつかうか... -> 標準ライブラリのにぶたんを使ってもいいよね...?
        if target in nums:
            return nums.index(target)
        return bisect_right(nums,target)
