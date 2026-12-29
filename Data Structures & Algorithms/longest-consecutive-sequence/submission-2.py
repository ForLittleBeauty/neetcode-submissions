class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        candidate = {}
        for num in nums_set:
            if num-1 not in nums_set:
                candidate[num] = 1
                t = num
                while t+1 in nums_set:
                    candidate[num] += 1
                    t += 1
        return max(candidate.values()) if candidate.values() else 0