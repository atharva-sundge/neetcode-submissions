class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_dict = {}
        lst1 = []
        for i in nums:
            if i in nums_dict:
                nums_dict[i] = nums_dict[i]+1
            else:
                nums_dict[i] = 1
        lst = sorted(nums_dict.keys(), key=lambda v:nums_dict[v], reverse=True)
        for i in range(k):
            lst1.append(lst[i])
        return lst1
            