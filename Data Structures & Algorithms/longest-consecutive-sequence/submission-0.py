class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        max_counter = 0

        for num in nums_set:
            if num - 1 not in nums_set:        # start of a sequence
                current_counter = 1
                while num + current_counter in nums_set:
                    current_counter += 1
                max_counter = max(max_counter, current_counter)

        return max_counter