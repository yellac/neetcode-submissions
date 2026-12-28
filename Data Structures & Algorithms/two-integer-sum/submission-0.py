class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        s_dict = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in s_dict:
                return [s_dict[complement], i]
            else:
                s_dict[num] = i