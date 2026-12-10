class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or not s:
            return ""

        # count what we need
        need = {}
        for ch in t:
            need[ch] = need.get(ch, 0) + 1

        have = {}
        need_types = len(need)     # number of distinct chars we must satisfy
        formed = 0                 # how many distinct chars currently satisfied

        best_len = float('inf')
        best_l = 0

        l = 0
        for r in range(len(s)):
            ch = s[r]
            have[ch] = have.get(ch, 0) + 1

            # if this char is required and we just met its required count
            if ch in need and have[ch] == need[ch]:
                formed += 1

            # try to shrink while window is valid
            while formed == need_types:
                window_len = r - l + 1
                if window_len < best_len:
                    best_len = window_len
                    best_l = l

                # remove s[l] from window
                left_char = s[l]
                have[left_char] -= 1

                # if we drop below required count, window becomes invalid
                if left_char in need and have[left_char] < need[left_char]:
                    formed -= 1

                l += 1

        return "" if best_len == float('inf') else s[best_l: best_l + best_len]