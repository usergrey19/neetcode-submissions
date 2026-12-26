from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        my_dict = defaultdict(int)
        my_dict2 = defaultdict(int)

        for ch in range(len(s)):
            my_dict[s[ch]] += 1
            my_dict2[t[ch]] += 1
        if my_dict != my_dict2:
            return False
        else:
            return True