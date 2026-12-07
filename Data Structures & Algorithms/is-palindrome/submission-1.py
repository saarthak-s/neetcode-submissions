class Solution:
    def isalphanum(self,s:str):
        return (
            (ord('0')<= ord(s)<= ord('9')) or 
            (ord('A')<= ord(s)<= ord('Z')) or 
            (ord('a')<= ord(s)<= ord('z'))
            )
            
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s)-1

        while left<right:
            while not self.isalphanum(s[left]) and left<right:
                left+=1
            while not self.isalphanum(s[right]) and left<right:
                right-=1

            if s[left].lower() != s[right].lower():
                return False
            left +=1
            right-=1
        return True
        