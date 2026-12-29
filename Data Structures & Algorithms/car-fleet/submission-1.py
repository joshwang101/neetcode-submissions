class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        fleets = len(position)
        cars = sorted(zip(position, speed), reverse=True)


        for pos, spd in cars:
            time = (target - pos) / spd

            if stack and time <= stack[-1]:
                fleets -= 1
            else:
                stack.append(time)
                
        return fleets