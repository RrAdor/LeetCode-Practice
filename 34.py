class Solution:
    def search(self, nums, target, leftbias):
        left, right = 0, len(nums)-1
        ans = -1
        while left <= right:
            mid = (left+right)//2
            if target > nums[mid]:
                left = mid + 1
            elif target < nums[mid]:
                right = mid - 1
            else:
                ans = mid
                if leftbias:
                    right = mid - 1
                else:
                    left = mid + 1
        
        return ans

    def searchRange(self, nums: list[int], target: int) -> list[int]:
        left = self.search(nums, target, True)
        right = self.search(nums, target, False)
        return [left, right]

        


        