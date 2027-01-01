class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i, j in enumerate(nums):
            for k, v in hashmap.items():
                if (j + k == target and i != v):
                    return [i, v] if i < v else [v, i]
            hashmap[j] = i

        