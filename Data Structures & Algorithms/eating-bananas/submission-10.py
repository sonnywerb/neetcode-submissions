class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort()
        n = len(piles)

        min_k = piles[n - 1]
        l, r = 1, piles[n - 1]

        while l <= r:
            m = l + ((r - l) // 2)
            
            hours = 0
            for j in range(len(piles)):
                hours += math.ceil(piles[j] / m)
            if hours <= h:
                min_k = min(min_k, m)
                r = m - 1
            else:
                l = m + 1
        
        return min_k
            
            

            
        