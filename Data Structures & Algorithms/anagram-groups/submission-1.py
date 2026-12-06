class Solution:
    def let_counts(self, s: str) -> dict:
        res = {}
        for l in s:
            if l not in res:
                res[l] = 1
            else: 
                res[l] += 1
                
        return res
    
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}
        for s in strs:
            letters_counts = self.let_counts(s)
            key = tuple(sorted(letters_counts.items()))
            if key not in groups:
                groups[key] = [s]
            else:
                groups[key].append(s)

        return list(groups.values())