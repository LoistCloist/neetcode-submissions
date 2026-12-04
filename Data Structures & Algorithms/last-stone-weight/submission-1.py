class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        while (len(stones) > 1):
            stones.sort()
            x = stones[len(stones)-1]
            y = stones[len(stones)-2]
            if x == y:
                stones.remove(x)
                stones.remove(y)
            elif x < y:
                stones.remove(x)
                stones.remove(y)
                stones.append(y-x)
            else:
                stones.remove(x)
                stones.remove(y)
                stones.append(x-y)
        if len(stones) == 1:
            return stones[0]
        elif len(stones) == 0:
            return 0

            
