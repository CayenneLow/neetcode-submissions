class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = list(zip(position, speed))
        pairs.sort(reverse=True)
        stack = []
        for (p, s) in pairs:
            t = (target - p) / s
            if len(stack) == 0: 
                stack.append(t)
            else:
                isFasterThanCarAhead = t <= stack[-1]
                if not isFasterThanCarAhead: 
                    stack.append(t)
        return len(stack)