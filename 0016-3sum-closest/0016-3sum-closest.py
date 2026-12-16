class Solution(object):
    def threeSumClosest(self, nums, target):
        nums.sort()
        best_sum = nums[0] + nums[1] + nums[2]

        for i in range(len(nums) - 2):
            start = i + 1
            end = len(nums) - 1

            while start < end:
                current = nums[i] + nums[start] + nums[end]

                if abs(current - target) < abs(best_sum - target):
                    best_sum = current

                if current < target:
                    start += 1
                elif current > target:
                    end -= 1
                else:
                    return current

        return best_sum
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        