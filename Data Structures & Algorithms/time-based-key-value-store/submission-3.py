class TimeMap:

    def __init__(self):
        self.hashmap = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hashmap[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        l, r = 0, len(self.hashmap[key]) - 1
        best_time, best_value = float('-inf'), ""
        while l <= r:
            mid = (l + r) // 2

            val, time = self.hashmap[key][mid]
            if time > timestamp:
                r = mid - 1
            else: # time is at or before timestamp
                if time > best_time:
                    best_value = val
                    best_time = time
                l = mid + 1
        
        return best_value