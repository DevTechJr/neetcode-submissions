class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        # Always binary search the smaller array
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)

        left, right = 0, m
        half = (m + n + 1) // 2

        while left <= right:
            i = (left + right) // 2
            j = half - i

            # Values immediately around the partitions
            A = nums1[i - 1] if i > 0 else float('-inf')
            B = nums1[i] if i < m else float('inf')

            C = nums2[j - 1] if j > 0 else float('-inf')
            D = nums2[j] if j < n else float('inf')

            # Found a valid partition
            if A <= D and C <= B:

                # Odd number of elements
                if (m + n) % 2:
                    return float(max(A, C))

                # Even number of elements
                return (max(A, C) + min(B, D)) / 2

            # Too many elements taken from nums1
            elif A > D:
                right = i - 1

            # Too few elements taken from nums1
            else:
                left = i + 1