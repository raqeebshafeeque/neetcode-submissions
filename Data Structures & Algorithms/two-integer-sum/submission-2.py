class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        checked_nums = {}
        for i in range(0, len(nums)):
            pair = target - nums[i]
            if pair not in checked_nums:
                checked_nums[nums[i]] = i
                print(checked_nums[nums[i]], nums[i], i)
                continue
            return sorted([i, checked_nums[pair]])
