class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        visited_index = {}

        for index, num in enumerate(nums):
            pair = target - num
            if pair in visited_index:
                return [visited_index[pair], index]
            visited_index[num] = index
        
        return []