class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hashMpp = {}
        for i in range(len(nums)):
            need = target - nums[i]
            if need in hashMpp:
                return [hashMpp[need], i]
            hashMpp[nums[i]] = i

        return [-1, -1]