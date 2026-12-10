class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        need = [0] * 26
        window = [0] * 26

        # build counts for s1 and first window of s2
        for i in range(len(s1)):
            need[ord(s1[i]) - ord('a')] += 1
            window[ord(s2[i]) - ord('a')] += 1

        if window == need:
            return True

        # slide window over s2
        left = 0
        for right in range(len(s1), len(s2)):
            # add new char on the right
            window[ord(s2[right]) - ord('a')] += 1
            # remove old char on the left
            window[ord(s2[left]) - ord('a')] -= 1
            left += 1

            if window == need:
                return True

        return False