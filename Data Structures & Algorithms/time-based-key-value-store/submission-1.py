class TimeMap:

    def __init__(self):
        self.timeMap = collections.defaultdict(list)
        self.valueMap = collections.defaultdict(dict)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.timeMap[key].append(timestamp)
        self.valueMap[key][timestamp]=value

    def get(self, key: str, timestamp: int) -> str:
        timestamps = self.timeMap[key]
        if len(timestamps) == 0 or timestamp<timestamps[0]:
            return ""
        l,r = 0,len(timestamps)-1
        while l<=r:
            m = l+(r-l)//2
            if timestamps[m] == timestamp:
                return self.valueMap[key][timestamps[m]]
            if timestamps[m] > timestamp:
                r = m - 1
            else:
                l = m + 1
        return self.valueMap[key][timestamps[r]]
