class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        occur_map = defaultdict(int)
        res = []
        freq = [[] for idx in range(len(nums) + 1)]
        for num in nums:
            occur_map[num] = occur_map[num] + 1
        
        for key, value in occur_map.items():
            freq[value].append(key)
        res = []
        for idx in range(len(freq) - 1, 0, -1):
            for n in freq[idx]:
                res.append(n)
                if len(res) == k:
                    return res
        return res
