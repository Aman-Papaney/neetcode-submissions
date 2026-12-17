class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        pairs = {}

        for i in range(len(nums)):
            if (target - nums[i]) in pairs.keys():
                return [pairs[target - nums[i]], i]
            pairs[nums[i]] = i
        
        return [0, 0]
