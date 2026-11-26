class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Time: O(n * k), Space: O(n * k) for storing output
        # n: Total number of strings
        # k: Max (or avg) string length
        # What makes two strings anagrams? Pattern!
        # Anagrams share the same character frequency signature
        groups = defaultdict(list)
        for s in strs: # runs n times
            count = [0] * 26
            for c in s: # runs k times atmost
                count[ord(c) - ord("a")] += 1
            groups[tuple(count)].append(s)
        return list(groups.values())