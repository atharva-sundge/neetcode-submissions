from collections import defaultdict
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict_check = defaultdict()
        for n in nums:
            if n in dict_check:
                return True
            else:
                dict_check[n] = 1

        return False
        