class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        t_start_index = 0

        if len(t) == 0 :
            if len(s) == 0:
                return True
            return False


        for s_index in range(len(s)):
            for t_index in range(t_start_index,len(t)):
                # 見つかった
                if s[s_index] == t[t_index]:
                    t_start_index = t_index+1
                    # もしsの最後の文字まで見てtの中にも見つかっていたら
                    if s_index == len(s)-1:
                        return True
                    break
                if t_index == len(t)-1:
                    return False

            if t_index == len(t)-1:
                return False
        # このTrueはlen(t)!=0 and len(s)==0の時に返される
        return True