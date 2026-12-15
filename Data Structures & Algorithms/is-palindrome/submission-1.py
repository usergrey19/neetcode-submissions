class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_new = s.lower()
        left = 0
        right = len(s)-1
        while left <= right:
            if s_new[left].isalnum() == False:
                left = left + 1
            elif s_new[right].isalnum() == False:
                right = right - 1
            elif s_new[left] != s_new[right]:
                return False
            else:
                left = left + 1
                right = right - 1
        return True