"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        starts = []
        ends = []
        res = 0

        for i in intervals:
            starts.append(i.start)
            ends.append(i.end)
        
        starts = sorted(starts)
        ends = sorted(ends)


        count = 0

        s = 0
        e = 0

        while s < len(starts) and e < len(ends):
            if starts[s] < ends[e]:
                count += 1
                s += 1
            else:
                count -= 1
                e += 1
            
            res = max(res, count)

        return res
        




