#Time complexity O(n)
#Space complexity O(n)

# def ispalindrome(strings):
#     newstr = ' '
#     for c in strings:
#         if c.isalnum():
#             newstr += c.lower()
#     print(newstr)
#     if newstr == newstr[::-1]:
#         print(True)
#     else:
#         print(False)

# strings = "Was it a car or a cat I saw?"
# ispalindrome(strings)

#Time complexity O(n)
#Space complexity O(1)

class Solution:
    def is_palindrome(self, s):
        l, r = 0, len(s)-1

        while l < r:
            while l < r and not self.alphanum(s[l]):
                l +=1
            while r > l and not self.alphanum(s[r]):
                r -=1
        #     if s[l].lower() != s[r].lower():
        #         return False
        # return True
        if s[l].lower() != s[r].lower():
            print(False)
        else:
            print(True)

    def alphanum(self,c):
        return (ord('A') <= ord(c) <= ord('Z') or
                ord('a') <= ord(c) <= ord('z') or
                ord('0') <= ord(c) <= ord('9'))    

s = "Was it a car or a cat I saw?"
solution = Solution()
print(solution.is_palindrome(s))