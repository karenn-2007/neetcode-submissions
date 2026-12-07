class Solution:
    def num_counts(self, nums_lst: list[int]) -> dict:
        c = {}
        for num in nums_lst:
            if num not in c:
                c[num] = 1
            else:
                c[num] += 1
                
        return c
    
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = self.num_counts(nums)
        sorted_counts = dict(
            sorted(
                counts.items(), key=lambda item: item[1]    
            )
        )
        k_most_frequent = list(sorted_counts.keys())[-k:]

        return k_most_frequent