class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1 
        while left <= right:
            mid = (right-left) // 2 + left
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                # the number we're searching for is on the left 
                left = mid + 1 
            else:
                # the number we're searching for is on the right 
                right = mid - 1 
        return -1 
        