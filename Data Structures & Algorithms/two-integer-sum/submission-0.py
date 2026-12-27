class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevMap = {}
        for i, num in enumerate(nums):
            res = target - num
            if res in prevMap:
                return [prevMap[res], i]
            prevMap[num] = i
        return    
