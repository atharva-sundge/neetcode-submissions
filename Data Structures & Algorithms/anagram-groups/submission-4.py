from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_list = []
        anagram_dict = defaultdict(list)

        for str in strs:
            sorted_str = tuple(sorted(str))

            anagram_dict[sorted_str].append(str)



        for anagram in anagram_dict.values():
            anagram_list.append(anagram)
        
        return anagram_list