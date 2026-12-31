class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_prod = [1]
        right_prod = [1]
        ans = []
        n = len(nums)
        for i in range(n-1):
            left_prod.append(nums[i] * left_prod[-1])
            right_prod.append(nums[n - 1  - i]* right_prod[-1])
        right_prod.reverse()
        for i in range(len(left_prod)):
            ans.append(left_prod[i] * right_prod[i])
        return ans