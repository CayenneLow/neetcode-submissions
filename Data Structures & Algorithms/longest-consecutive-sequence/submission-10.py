class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_len = 0
        num_map = {}
        for n in nums:
            if n in num_map:
                continue
            prev_len = num_map.get(n - 1, 0)
            next_len = num_map.get(n + 1, 0)
            new_len = prev_len + next_len + 1
            max_len = max(max_len, new_len)
            num_map[n] = new_len

            num_map[n - prev_len] = new_len
            num_map[n + next_len] = new_len
        return max_len