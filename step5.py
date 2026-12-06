## Counterを使って書く修正版

## 参考資料
# https://github.com/tNita/arai60/pull/15/changes/BASE..e9ca2a80fb0303ba2123b27b5059c4ab98edc99d#diff-f5212d3af1a56ad98f27100f1fc3ab81096e5caa8fbf5e0e0f78864ad22b24fc
# https://github.com/officermushroom-dotcom/leetcode_practice/pull/5/changes/7f93c1b7329937e4fd331fdab738e205bd8d2be2

from collections import Counter

class Solution:
    def firstUniqChar(self,s:str) -> int:
        char_to_count = Counter(s) # forやdictの初期化がいらない、サクッと書ける
        for index,char in enumerate(s):
            if char_to_count[char] == 1:
                return index
        return -1
        