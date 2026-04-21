

class Solution():
    def __init__(self):
        pass

    def twoSum(self, numbers, target):
        obj = {}
        for i, num in enumerate(numbers):
            if num in obj:
                return [obj[num] + 1, i + 1]
            obj[target- num] = i

instance = Solution()
print('twoSum solution', instance.twoSum([11, 15, 2, 7], 9))

