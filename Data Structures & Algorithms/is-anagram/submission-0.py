class Solution:
    def calc_counts(self, s: str):
        counts = {}
        for l in s:
            if l not in counts:
                counts[l] = 1
            else:
                counts[l] += 1
        return counts

    def isAnagram(self, s: str, t: str) -> bool:
        # return sorted(s) == sorted(t)
        s_counts = self.calc_counts(s)
        t_counts = self.calc_counts(t)

        return s_counts == t_counts