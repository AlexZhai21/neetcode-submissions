class Solution:
    def search(self, nums: List[int], target: int) -> int:
        pivot = 0
        def bin_search(l, r):
            while l <= r:
                m =  (l + r)//2
                if nums[m] == target:
                    return m
                elif nums[m] < target:
                    l = m +  1
                else:
                    r = m - 1
            return -1
        n = len(nums)
        l = 0
        r = n - 1
        while l <= r: #normally, the middle  should be between the left and right, if the middle is greatr  than the right, then p ivot is to t he r ight,  if  middle  is less  thanthe  left,pivot is on t he left.
            m = (r +  l)//2
            n_m = nums[m]
            n_l = nums[l]
            n_r  =  nums[r]
            print(n_m)
            if (m-1 < 0 or (m - 1 >= 0 and nums[m-1] >= n_m)) and ((m + 1 <= n-1 and nums[m + 1] >= n_m) or m + 1 > n-1): #found pivot
                
                #found the  pivot
                print("found  pivot")
                pivot = m
                break
            if n_m < nums[0]: #pivot is on the left
                r = m-1
            else:
                l = m +1
        left_side = bin_search(0, pivot)
        right_side = bin_search(pivot, n-1)

        if left_side != -1:
            return left_side
        else:
            return right_side
        





        
