class Solution:
    def isValid(self, s: str) -> bool:
        if (len(s)) <= 1:
            return False
        par_map = {")" : "(",
                   "]" : "[",
                   "}" : "{"
                  }
        cache = []
        for ch in s:
            if ch in par_map:
                if not cache:
                    return False
                c = cache.pop()
                if par_map[ch] != c:
                    return False
            else:
                cache.append(ch)
        return not cache
        