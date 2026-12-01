class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = [(p, s) for p, s in zip(position, speed)]
        pairs.sort(reverse=True)

        stack = [pairs[0]]
        for i, pair in enumerate(pairs):
            if i == 0:
                continue
            time = (target - pair[0]) / pair[1]
            stack_time = (target - stack[-1][0]) / stack[-1][1]

            if stack and time <= stack_time: 
                pass
            else:
                stack.append(pair)
            print(stack)
        return len(stack)


