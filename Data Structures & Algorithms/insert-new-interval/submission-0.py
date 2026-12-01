class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals.sort(key = lambda x: x[0])
        result = []
        for idx, interval in enumerate(intervals):
            if interval[1] < newInterval[0]: #不重疊左邊，直接放入
                result.append(interval)
            elif interval[0] > newInterval[1]:
                result.append(newInterval)
                return result+intervals[idx:]
            else:
                newInterval = [min(interval[0], newInterval[0]), max(interval[1], newInterval[1])]
        
        result.append(newInterval)  # edge case 完全沒有任何右邊的區間
        return result