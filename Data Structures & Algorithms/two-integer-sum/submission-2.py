class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sums = list()
        for i in range(len(nums)):
            remain = target - nums[i]
            for j in range(len(nums)):
                if (i != j and nums[j] == remain):
                    sums.append(i)
                    sums.append(j)
                    return sums          

                