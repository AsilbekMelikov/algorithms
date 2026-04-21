
from typing import List

test_case = [7,0,9,6,9,6,1,7,9,0,1,2,9,0,3]


class Solution:

    def jump(self, nums: List[int]) -> int:


        max_jump = 0
        min_count = 0
        n = len(nums)
        i = 0

        while i < n:

            # max_jump = max(max_jump, i + nums[i])
            jump_range = n - 1 if max_jump >= n-1 else max_jump
            print('before for ', max_jump)
            prev = max_jump
            for j in range(i, jump_range + 1):
                max_jump = max(max_jump, j + nums[j])
                i += 1
            print('max_jump', max_jump)
            if prev != max_jump:
                min_count += 1
            if max_jump >= n- 1:
                return min_count

instance = Solution()
print(instance.jump(test_case))



