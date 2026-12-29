class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        L, R = 1, max(piles)

        while L < R: 
            k = (L + R) // 2
            hr = 0
            for i in range(len(piles)):
                if piles[i] == 1:
                    hr += 1
                elif piles[i] % k == 0:
                    hr += piles[i] // k
                else:
                    hr += piles[i] // k + 1
        
            if hr <= h:
                R = k
            else:
                L = k + 1
            
        return R


        