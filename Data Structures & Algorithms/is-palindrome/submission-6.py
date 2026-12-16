class Solution:
    def isPalindrome(self, s: str) -> bool:
        if len(s) <= 1:
            return True
        s = "".join(char.lower() for char in s if char.isalnum())
        i, j = 0, len(s) - 1
        while i < j:
            print(i, j)
            if s[i] == s[j]:
                i += 1
                j -= 1
            else:
                return False
        
        return True
        