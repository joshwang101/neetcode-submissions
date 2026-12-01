class TimeMap:

    def __init__(self):
        self.keyStore = {}  

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.keyStore:
            self.keyStore[key] = []
        self.keyStore[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        # implement binary search over the timestamps
        values = self.keyStore.get(key, [])
        low, high = 0, len(values) - 1
        res = ["", -1]

        while low <= high:
            mid = (low + high) // 2

            if values[mid][1] == timestamp:
                return values[mid][0]
            elif values[mid][1] < timestamp:
                if values[mid][1] > res[1]:
                    res = values[mid]
                    
                low = mid + 1
            else:
                high = mid - 1
            
        return res[0]
