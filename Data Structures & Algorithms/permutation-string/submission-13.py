class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count_s1 = Counter(s1)
        l = 0
        length = len(s1)


        for r in range(length, len(s2) + 1):
            count_s2 = Counter(s2[l:r])
            if count_s1 == count_s2:
                return True
            l += 1
        return False
