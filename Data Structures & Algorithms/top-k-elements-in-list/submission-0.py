class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for x in nums:
            freq[x] = freq.get(x,0) + 1

        n = len(nums)
        buckets = [[] for _ in range(n+1)]
        for val, f in freq.items():
            buckets[f].append(val)

        res = []
        f = n
        while f > 0 and len(res) < k:
            if buckets[f]:
                for val in buckets[f]:
                    res.append(val)
                    if len(res) == k:
                        break
            f -= 1

        return res


    