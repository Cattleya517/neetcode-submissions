class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        isum, nsum = 0, 0
        for idx, n in enumerate(nums):
            isum += idx
            nsum += n

        return isum + len(nums) -nsum