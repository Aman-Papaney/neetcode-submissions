class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        pre_product: List[int] = [1]
        prev = 1
        for i in range(len(nums) - 1):
            prev *= nums[i]
            pre_product.append(prev)
        
        prev = 1
        post_product: List[int] = [1] * len(nums)
        for i in range(len(nums) - 1, -1, -1):
            post_product[i] = prev
            prev *= nums[i]
            


        res: List[int] = []
        for i in range(len(nums)):
            res.append(pre_product[i] * post_product[i])
        
        return res


        

        

        