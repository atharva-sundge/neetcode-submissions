class Solution:
    def carFleet(self, target: int, position, speed) -> int:
        cars = list(zip(position, speed))
        cars.sort()  # sort by position ascending

        stack = []   # stack of fleet times
        for pos, spd in reversed(cars):
            time = (target - pos) / spd
            if not stack or time > stack[-1]:
                stack.append(time)
            # else: time <= stack[-1], it catches up -> same fleet

        return len(stack)