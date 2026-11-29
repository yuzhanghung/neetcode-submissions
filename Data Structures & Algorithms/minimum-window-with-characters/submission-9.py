class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        l = 0
        res = ""
        count_t = Counter(t)
        count_s = {}
        have = 0
        need = len(count_t)

        for r in range(len(s)):
            if s[r] in count_t:
                count_s[s[r]] = count_s.get(s[r], 0) + 1
                if count_s[s[r]] == count_t[s[r]]:
                    have += 1
                    while have == need:
                        if res == "" or r - l + 1 < len(res):
                            res = s[l:r+1]
                        if s[l] in count_t:
                            count_s[s[l]] -= 1
                            if count_s[s[l]] < count_t[s[l]]:
                                have -= 1
                        
                        l += 1
                    
        
        return res




