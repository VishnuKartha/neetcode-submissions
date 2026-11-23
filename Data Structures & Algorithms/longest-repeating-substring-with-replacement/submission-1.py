#Input: s = "XYYX", k = 2
#            L
#            R
# Edit distance = max_freq
# 
# if (R-L) + 1 - max_freq < k:
#.   res = max(res, R - L + 1)
#  
#

"XYYX" 
"""

L R res freqs
0 0 2   [X]
0 1 2   [X,y]
0 2 3  [X,y,X]
0 3 


"""

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        R = 0
        L = 0 
        freqs = [0] * 26
        res = k
        for R in range(len(s)):
            freqs[ord(s[R]) - ord("A")] +=1
            if R < k:
                continue                
            needed_replacements = R - L + 1 - max(freqs) 
            if needed_replacements > k:
                freqs[ord(s[L]) - ord("A")] -= 1
                L+=1
            else:
                res = max(res, R - L + 1)
        return res


        
        