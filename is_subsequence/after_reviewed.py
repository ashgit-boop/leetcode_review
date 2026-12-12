# レビューをいただいた後の最終版
# two pointerで

## 直したこと
# 二項演算子の左右の空白は統一すること
# 最後のreturnをシンプルにすること
# : の前に空白は空けないこと
# (このコードでは使わないが),の後は空白を入れる

class Solution:
    def isSubseqence(self, s: str, t: str) -> bool:
        s_index = 0
        t_index = 0
        
        while s_index < len(s) and t_index < len(t):
            if s[s_index] == t[t_index]:
                s_index += 1
                t_index += 1
                continue
            t_index += 1
        
        return s_index == len(s)