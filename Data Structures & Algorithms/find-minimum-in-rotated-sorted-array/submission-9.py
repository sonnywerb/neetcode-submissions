class Solution:
    def findMin(self, nums: List[int]) -> int:
        # if len(nums) == 1:
        #     return nums[0]
        # if len(nums) == 2:
        #     return nums[0] if nums[0] < nums[1] else nums[1]

        min_element = nums[0]

        l, r = 0, len(nums) - 1
        while l <= r:
            m = l + ((r - l) // 2)
            min_element = min(nums[m], min_element)
            
            if nums[m] < nums[r]:
                r = m - 1
            else:
                l = m + 1

        return min_element
        