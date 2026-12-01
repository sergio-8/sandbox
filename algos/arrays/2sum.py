class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        start = 0
        end = len(nums)-1
        seen = {}
        eccolo = []

        while not eccolo:
            seen[nums[start]]= start

            start += 1

            cerca = target - nums[start]
            if cerca in seen:
                questo =seen[cerca] 

                eccolo += [start, questo]

        return eccolo  


sol = Solution()
nums = [3, 4, 5, 6]
target = 7
print(sol.twoSum(nums, target))
