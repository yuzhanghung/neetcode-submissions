class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        if Counter(s) == Counter(t):
            return s

        need = Counter(t)
        have = {}
        res = ""
        formed = 0

        l = 0
        for r in range(len(s)):
            if s[r] in need:
                have[s[r]] = have.get(s[r], 0) + 1
            
                if have[s[r]] == need[s[r]]:
                    formed += 1
            
            while formed == len(need):
                res = s[l:r + 1] if res == "" or (r - l + 1) < len(res) else res
                if s[l] in need:
                    have[s[l]] -= 1
                    if have[s[l]] < need[s[l]]:
                        formed -= 1
                l += 1

        return res