class Solution:
    def firstUniqChar(self, s: str) -> int:

        if len(s) == 1:
            return 0

        visited = []

        for head_idx in range(len(s)-1):

            if s[head_idx] not in visited:
                visited.append(s[head_idx])
            
            else:
                continue

            for tail_idx in range(head_idx + 1,len(s)):

                if s[head_idx] == s[tail_idx]:
                    break

                if tail_idx == len(s)-1:
                    return head_idx 

        if s[head_idx + 1] not in visited:
                return head_idx + 1

        return -1        


                        
