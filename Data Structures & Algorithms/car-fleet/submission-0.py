class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 0
        max_time = 0
        # target = speed * t + position_0
        # t = (target - position) / speed
        position, speed = zip(*sorted(
            zip(position, speed), reverse = True))
        position, speed = list(position), list(speed)
        # print(position, speed)
        for i in range(len(speed)):
            time = (target - position[i]) / speed[i]
            # print(time, max_time)
            if max_time < time:
                fleets += 1
            max_time = max(max_time, time)
        # print(fleets)
        return fleets
        
        