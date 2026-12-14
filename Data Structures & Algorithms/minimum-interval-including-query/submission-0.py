import heapq

class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:

        intervals.sort(key=lambda x: x[0])

        # Preserve original query indices
        sorted_queries = sorted((q, i) for i, q in enumerate(queries))

        res = [-1] * len(queries)

        # (interval_length, right_endpoint)
        min_heap = []

        j = 0

        for q, idx in sorted_queries:

            # Add all intervals that have started
            while j < len(intervals) and intervals[j][0] <= q:
                l, r = intervals[j]
                length = r - l + 1

                heapq.heappush(min_heap, (length, r))
                j += 1

            # Remove intervals that have already ended
            while min_heap and min_heap[0][1] < q:
                heapq.heappop(min_heap)

            # Smallest valid interval
            if min_heap:
                res[idx] = min_heap[0][0]

        return res