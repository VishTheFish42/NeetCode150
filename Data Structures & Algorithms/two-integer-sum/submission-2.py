class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # hash table mapping number to index
        nums_hash = {}
        
        # iterate across every number
        for index, num in enumerate(nums):
            # insert current num with index in hash table if difference doesn't exist
            if (target - num) in nums_hash:
                return [nums_hash[target - num], index]
            else:
                nums_hash[num] = index