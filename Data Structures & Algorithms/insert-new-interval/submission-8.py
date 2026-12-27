class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        new_interval_list = []
        appended = False

        for interval in intervals:
            if interval[1] < newInterval[0]:
                # entirely before newInterval
                new_interval_list.append(interval)
            elif interval[0] > newInterval[1]:
                # entirely after newInterval
                if not appended:
                    new_interval_list.append(newInterval)
                    appended = True
                new_interval_list.append(interval)
            else:
                # overlap: grow newInterval, but don't append it yet
                newInterval = [
                    min(newInterval[0], interval[0]),
                    max(newInterval[1], interval[1]),
                ]

        # nothing came after newInterval, so it still needs adding
        if not appended:
            new_interval_list.append(newInterval)

        return new_interval_list