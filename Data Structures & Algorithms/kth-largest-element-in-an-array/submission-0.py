class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        buckets: list[int] = [0 for i in range(2001)]
        # buckets[0] -> -1000
        # buckets[1000] -> 0
        # buckets[2000] -> 1000

        for num in nums:
            buckets[num + 1000] += 1
            # print("added")

        # go from right to left k times
        # return that item

        kth = 0

        for i, count in enumerate(reversed(buckets)):
            kth += count
            # print("kth", kth)

            if kth >= k:
                return -(i - 1000)
