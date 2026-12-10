class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = {}
        for s in strs:
            freq = [0] * 26
            for ch in s:
                freq[ord(ch) - ord('a')] += 1

            key = tuple(freq)
            if key in group:
                group[key].append(s)
            else:
                group[key] = [s]
        return list(group.values())
        