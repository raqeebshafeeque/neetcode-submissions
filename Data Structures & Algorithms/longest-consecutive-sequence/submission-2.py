class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_len = 0
        num_set = set(nums)

        for num in num_set:
            if (num - 1) not in num_set:
                seq_len = 1
                while (num +seq_len) in num_set:
                    seq_len += 1   
                max_len = max(max_len, seq_len)
        
        return max_len
            
            