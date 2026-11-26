class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        occur_map = defaultdict(int)
        res = []
        freq = [[] for idx in range(len(nums) + 1)]

        # Count frequency of each number
        for num in nums:
            occur_map[num] = occur_map[num] + 1
        

        # Bucket numbers by frequency:
        # freq[i] contains numbers appearing exactly i times
        for key, value in occur_map.items():
            freq[value].append(key)

        # Traverse buckets from highest frequency to lowest
        # until top k elements are collected
        res = []
        for idx in range(len(freq) - 1, 0, -1):
            for n in freq[idx]:
                res.append(n)
                if len(res) == k:
                    return res
        return res
