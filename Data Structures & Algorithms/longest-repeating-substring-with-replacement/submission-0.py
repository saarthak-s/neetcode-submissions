class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        freq = {}
        best = 0 
        
        for r in range(len(s)):
            freq[s[r]] = freq.get(s[r],0)+1
            max_f = max(freq.values())

            if (r-l+1) - max_f > k:
                freq[s[l]] -=1
                l+=1
            best = max(best,r-l+1)
        return best

        