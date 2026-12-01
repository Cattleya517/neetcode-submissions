class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        result = [intervals[0]]
        for idx, interval in enumerate(intervals):
            if idx == 0:
                continue
            start, end = interval
            if start <= result[-1][1]:
                #result[-1] = [intervals[idx-1][0], max(end, intervals[idx-1][1])]
                result[-1] = [result[-1][0], max(end, result[-1][1])]
            else:
                result.append(interval)
        return result