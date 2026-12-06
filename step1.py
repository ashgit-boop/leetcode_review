class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        
        if len(nums) < 2:
            return []

        # 特殊ケースでネストを下げる時はネストを深くしない。
        for head_idx in range(len(nums)-1):
            for tail_idx in range(head_idx+1 ,len(nums)):
                if nums[head_idx] + nums[tail_idx] == target:
                    return [head_idx,tail_idx]
