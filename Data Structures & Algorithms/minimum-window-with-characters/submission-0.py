class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l = 0
        best = ""
        freq ={}
        for c in t:
            freq[c] = freq.get(c,0)+1
        need = len(freq)
        
        win = {}
        have = 0

        for r in range(len(s)):
            win[s[r]] = win.get(s[r],0) + 1
            if s[r] in freq and win[s[r]] == freq[s[r]]:
                have +=1

            while have == need:
                if best == "" or (r-l+1) < len(best):
                    best = s[l:r+1]

                win[s[l]] -=1

                if s[l] in freq and win[s[l]] < freq[s[l]]:
                    have -=1

                l+=1

        return best

            
            

                
            
            



        



        