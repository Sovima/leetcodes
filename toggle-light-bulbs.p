class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        t = [0 for i in range(101)]

        for b in bulbs:
            t[b] = not t[b]
        
        return [i for i in range(101) if t[i]]
        
