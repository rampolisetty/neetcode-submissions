class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0
        r = 0
        k = len(s1)
        act_map = {}
        exp_map = {}

        for c in s1:
            exp_map[c] = exp_map.get(c, 0) + 1
        
        for r in range(len(s2)):
            act_map[s2[r]] = act_map.get(s2[r], 0) + 1
            
            if r - l + 1 == k:
                if exp_map == act_map:
                    return True
                else:
                    act_map[s2[l]] -= 1
                    if act_map[s2[l]] == 0:
                        del act_map[s2[l]]
                    l += 1
        return False
        