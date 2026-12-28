"""A string is a palindrome when it reads the same from
left to right as from right to left, like level. Write a 
function that gets a string s of lowercase English letters 
and returns true if s is a palindrome and false otherwise.
"""

s = "racecar"
def isPalindrome(s):
    if s[::-1] == s:
        return True
    else:
        return False
res = isPalindrome(s)
print(res)