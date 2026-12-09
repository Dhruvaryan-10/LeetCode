from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = defaultdict(set)
        for old, new in mappings:
            allowed[old].add(new)
            
        m, n = len(s), len(sub)
        
        for i in range(m - n + 1):
            for j in range(n):
                if s[i + j] != sub[j] and s[i + j] not in allowed[sub[j]]:
                    break
            else:
                return True
                
        return False