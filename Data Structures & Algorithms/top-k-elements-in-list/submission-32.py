class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # each index i holds an array of elements that says that element occurs i times in nums
        buckets = [[] for _ in range(len(nums) + 1)]

        counts = {}

        for num in nums:
            if num in counts:
                counts[num] += 1
            else:
                counts[num] = 1

        for num, count in counts.items():
            buckets[count].append(num)

        res = []

        i = 0

        for n in range(len(buckets) - 1, -1, -1):
            curBucket = buckets[n]
            for x in curBucket:
                res.append(x)
                i += 1
                if i >= k:
                    break
            if i >= k:
                break

        return res