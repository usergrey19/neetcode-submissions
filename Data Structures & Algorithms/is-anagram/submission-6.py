class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else:
            str = ''.join(sorted(s))
            tsr = ''.join(sorted(t))
            if str == tsr:
                return True
            else:
                return False