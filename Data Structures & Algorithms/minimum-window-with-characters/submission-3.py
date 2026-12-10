class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or not s:
            return ""
            
        freq = {}
        for c in t:
            freq[c] = freq.get(c, 0) + 1
            
        need = len(freq)
        win = {}
        have = 0
        
        res = [-1, -1]
        min_len = float("inf")
        l = 0

        for r in range(len(s)):
            win[s[r]] = win.get(s[r], 0) + 1
            if s[r] in freq and win[s[r]] == freq[s[r]]:
                have += 1

            while have == need:
                if (r - l + 1) < min_len:
                    res = [l, r]
                    min_len = r - l + 1

                win[s[l]] -= 1
                if s[l] in freq and win[s[l]] < freq[s[l]]:
                    have -= 1
                l += 1

        l, r = res
        return s[l:r+1] if min_len != float("inf") else ""
