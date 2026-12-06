# O(N)で求める

## 参考資料:
# https://github.com/Mahiro-3612/leetcode/pull/1/changes/BASE..31e7bc719e8b33d4b7123ee1781fad1741be23ca#diff-33a1ca10595b799ae40fae6915db1490928804892b364f1f7d7a7a357084f105
# https://github.com/tNita/arai60/pull/1/changes/b6a22af6bd0f56abc032edbc7317e8358e3a2258#diff-cd0e5f32047891b6f535a8e7a2378b9c0912cd8b181522bd5e9524fe880f5fab

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        #num_to_index = {val:idx for idx,val in enumerate(nums) } 見たやつを後で追加していけばいい
        num_to_index = {}
        for index,value in enumerate(nums):
            complement = target - value
            if complement in num_to_index:
                return [index, num_to_index[complement]]
            num_to_index[value] = index
        raise Exception("Answer does not exist!") # 問題的に例外はなさそうだったのでエラーを書く発想がなかった    
    