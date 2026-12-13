class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        product = [1 for _ in range(len(nums))]

        for i in range(len(nums)):
            product[i] = product[i-1] * nums[i-1] if i > 0 else 1
        
        track = nums[-1]
        for i in range(len(nums) - 1, -1, -1):
            product[i] = product[i] * track if i < len(nums) - 1 else product[i]
            track = track * nums[i] if i < len(nums) - 1 else track
        
        return product