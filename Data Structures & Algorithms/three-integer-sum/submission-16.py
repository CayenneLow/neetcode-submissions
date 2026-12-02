class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort() # [-4, -1, -1, 0, 1, 2]
        pinned = 0
        while pinned < len(nums) and nums[pinned] <= 0:
            l = pinned + 1
            r = len(nums) - 1 
            while l < r:
                tsum = nums[pinned] + nums[l] + nums[r]
                if tsum > 0:
                    r -= 1
                elif tsum < 0:
                    l += 1
                else:
                    res.append([nums[pinned], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < len(nums) and nums[l] == nums[l-1]:
                        l += 1
            pinned += 1
            while pinned < len(nums) and nums[pinned] == nums[pinned-1]:
                pinned += 1

        return res