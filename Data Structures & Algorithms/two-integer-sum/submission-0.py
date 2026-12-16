class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # length is equal to 2 --> only one possible answer
        if (len(nums) == 2):
            return [0, 1]

        # store elements of nums with indices in running hash table
        nums_hash = {}
        
        for index, num in enumerate(nums):
            if (target - num) in nums_hash:
                return [nums_hash[target - num], index]
            else:
                nums_hash[num] = index