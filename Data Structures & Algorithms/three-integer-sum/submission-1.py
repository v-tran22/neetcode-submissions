class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort() 

        for index, val in enumerate(nums):
            if val > 0: # Impossible - No negatives cant get zero
                break

            if index > 0 and val == nums[index - 1]:
                continue #Check for duplicate 

            l = index + 1
            r = len(nums) - 1
            while l < r:
                threeSum = val + nums[l] + nums[r]
                if threeSum > 0: #If sum is too big, shift to right (decrease nums[r])
                    r -= 1
                elif threeSum < 0: #If sum is too small, shift to left (increase nums[l])
                    l += 1
                else:
                    res.append([val, nums[l], nums[r]]) #Found, append all nums
                    l += 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1

        return res