# 二回ループを回す時の修正版

class Solution:
    def firstUniqChar(self, s: str) -> int:
        
        if len(s) == 1:
            return 0
        
        seen = []
        
        for left_index in range(len(s)-1):
            if s[left_index] in seen:
                continue
            seen.append(s[left_index])
            
            for right_index in range(left_index+1, len(s)):
                if s[left_index] == s[right_index]:
                    break
                if right_index == len(s)-1:
                    return left_index
        
        if s[left_index+1] not in seen:
            return left_index + 1
        
        return -1
            