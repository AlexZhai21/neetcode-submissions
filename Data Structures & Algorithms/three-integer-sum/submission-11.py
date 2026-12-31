class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = []
        n = len(nums)
        nums.sort() #nlogn
        print(nums)
        i = 0
        prev_curr = None
        while i < n-2:
            print(prev_curr)
            print(nums[i])
            if nums[i] == prev_curr:
                i +=  1
            else:
                curr = nums[i]
                
                l = i + 1
                r = n - 1
                while l < r:
                    nums_l = nums[l]
                    nums_r = nums[r]
                    der_sum = nums_l + nums_r + curr
                
                    if nums_l + nums_r == -curr:
                        ans.append([curr, nums_l, nums_r])
                        
                    if der_sum < 0:
                        while l < r and nums[l] == nums_l:
                            l += 1
                    else:
                        while r > l and nums[r] == nums_r:

                            r -= 1
                i += 1
                prev_curr = curr
            
            
        return ans
            


       
        
        