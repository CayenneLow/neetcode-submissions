class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        s1_freq_map = [0] * 26
        for s in s1:
            index = ord(s) - ord('a')
            s1_freq_map[index] = s1_freq_map[index] + 1

        # initialise window
        l = 0
        r = 0
        window_freq_map = [0] * 26
        while r < len(s1):
            index = ord(s2[r]) - ord('a')
            window_freq_map[index] = window_freq_map[index] + 1
            r += 1

        if window_freq_map == s1_freq_map:
            return True

        r = len(s1) - 1
        while r < len(s2):
            print(f"window_freq_map: {window_freq_map}")
            print(f"s1_freq_map: {s1_freq_map}")
            if window_freq_map == s1_freq_map:
                return True
            r += 1
            if r < len(s2):
                window_freq_map[ord(s2[r]) - ord('a')] = window_freq_map[ord(s2[r]) - ord('a')] + 1
                window_freq_map[ord(s2[l]) - ord('a')] = window_freq_map[ord(s2[l]) - ord('a')] - 1
                l += 1
            
        return False