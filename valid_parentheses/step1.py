# 空間計算量 O(N)
# 時間計算量 O(N)
class Solution:
    def isValid(self, s: str) -> bool:
        # stackを作るかな
        stack = []
        parentheses = {"{":"}","[":"]","(":")"}

        for s_index in range(len(s)):
            if s[s_index] in parentheses:
                stack.append(s[s_index])
                continue
            elif s[s_index] in parentheses.values():
                if len(stack) == 0: # stackが空の時にpop()をするとエラーになるため
                    return False
                left_parentheses = stack.pop()
                if s[s_index] == parentheses[left_parentheses]:
                    continue
                else:
                    return False
        return len(stack) == 0
