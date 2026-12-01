class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_chars = defaultdict(int)
        for ch in t:
            t_chars[ch] += 1
        bestL = -1
        bestR =  len(s)
        matching = 0 
        window = defaultdict(int)
        l = 0 
        for r in range(len(s)):
            ch = s[r]
            if ch in t_chars:
                window[ch] +=1
                if window[ch] == t_chars[ch]:
                    matching += 1
                    while matching == len(t_chars):
                        if (r - l) < (bestR - bestL):
                            bestL = l
                            bestR = r
                        curr = s[l]
                        l+=1
                        if curr in t_chars:
                            if window[curr] == t_chars[curr]:
                                matching -=1
                            window[curr] -= 1
        if bestL == -1:
            return ""
        else:
            return s[bestL:bestR+1]
                




        
        """
        at each L,R we are checking for the smallest substring which ends at R 
Input: s = OUZODYX"AZV", t = "XYZ"
               L 
               R only incrfeases so if you have a solution with L now the next solutions can only be greater...
we only increment R to see when we have a substring
we only increment L when we know that we are creating a smaller substring from a previous solution.

                    R
OUZODYXAZV
t_freqs = {X:1, Y:1, Z: 1}
L R window matching
0 0 {X:0, Y:0, Z:0} 0
0 1 {X:0, Y:0, Z:0} 0  
0 2 {X:0, Y:0, Z:1} 1
0 3 {X:0, Y:0, Z:1} 1
0 4 {X:0, Y:0, Z:1} 1
0 5 {X:0, Y:1, Z:1} 2
0 6 {X:1, Y:1, Z:1} 3 (add_to_res (6-0 + 1))
1 6 {X:1, Y:1, Z:1} 3 (add_to_res (6-1 + 1))
2 6 {X:1, Y:1, Z:1} 3 (add_to_res (6-2 + 1))
3 6 {X:1, Y:1, Z:0} 2 
3 7 {X:1, Y:1, Z:0} 2 
3 8 {X:1, Y:1, Z:1} 3 
4 8 {X:1, Y:1, Z:1} 3 
5 8 {X:1, Y:1, Z:1} 3 (add_to_res (8 -5 + 1))
6 8 {X:1, Y:0, Z:1} 2
6 9 {X:1, Y:0, Z:1} 2


Window


L 0
R 6
while
matching = 3
Window {X:1, Y:1, Z:1}
res = (6-0 + 1) = 7



Output: "YXAZ                 



         
        """
        