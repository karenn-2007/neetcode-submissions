class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        # I have used "prefix - suffix" technique to solve this problem in O(n)

        l = len(nums)
        prefix, suffix = [1] * l, [1] * l
        for i in range(1, l): # from left to right
            prefix[i] = prefix[i - 1] * nums[i - 1]
        for j in range(l - 2, -1, -1): # from right to left
            suffix[j] = suffix[j + 1] * nums[j + 1]
        res = [
            left_mul * right_mul 
            for left_mul, right_mul in zip(prefix, suffix)
        ]
            
        return res