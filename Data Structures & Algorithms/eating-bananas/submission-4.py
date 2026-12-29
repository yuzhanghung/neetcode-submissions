class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        L, R = 1, max(piles)
        res = float("inf")

        while L <= R: 
            k = (L + R) // 2
            hr = 0
            for p in piles:
                if p == 1:
                    hr += 1
                elif p % k == 0:
                    hr += p // k 
                else:
                    hr += p // k + 1
    
            if hr <= h:
                res = min(res, k)
                R = k - 1
            else:
                L = k + 1
        
        return res