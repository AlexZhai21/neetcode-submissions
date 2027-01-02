class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        l = 0
        r = n-1
        while l < r:
            print(f"{l} vs {r}")
            m = (l + r)//2
            if nums[m] > nums[r]: #if nums[m] > nums[r], then m cannot hold the minimum
                l = m + 1
            else:
                r = m
        return nums[l]

        