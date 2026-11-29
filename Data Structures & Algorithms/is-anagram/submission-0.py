class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) == len(t)):
            sorted_s = sorted(s)
            sorted_t = sorted(t)

            for l in range(len(s)):
                if (sorted_s[l] == sorted_t[l]):
                    continue
                else:
                    return False
            return True

        else:
            return False
        
        