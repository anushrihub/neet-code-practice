# string1 = 'bat'
# string2 = 'teb'
# Output: False

# solution:1
# time complexity: O(n log n)
# def anagram(string1, string2):
#     if len(string1) == len(string2):
#         if sorted(string1) == sorted(string2):
#             print(True)
#         else:
#             print(False)

# string1 = 'bat'
# string2 = 'tab'
# anagram(string1,string2)

# solution:2
# time complexity: O(n)
# def anagram(s, t):
#     if len(s) != len(t):
#         print(False)
#     countS , countT = {}, {}
#     for i in range(len(s)):
#         countS[s[i]] = 1 + countS.get(s[i], 0)
#         countT[t[i]] = 1 + countT.get(t[i], 0)
#     if(countS == countT):
#             print(True)
#     else:
#         print(False)

# string1 = 'bat'
# string2 = 'tab'
# anagram(string1,string2)

# solution:3
# time complexity: O(n)

def anagram(s, t):
    if len(s) != len(t):
        return False
    countS, countT = {}, {}
    for i_indx, char in enumerate(s):
        countS[char] = 1 + countS.get(char,0)
        countT[t[i_indx]] = 1 + countT.get(t[i_indx],0)

    if countS == countT:
        print(True)
    else:
        print(False)

s = 'bak'
t = 'tab'
anagram(s,t)