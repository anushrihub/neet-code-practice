# time complexity O(n * m)
# space complexity O(m)
# Where n is the length of the string and m is the total number of unique characters in the string

# def lengthOfLongestSubstring(strs):
#     res = 0
    
#     for i in range(len(strs)): #it is a start index of substring#
#         chartset = set()
#         for j in range(i, len(strs)): #it is a end index of substring#
#             if strs[j] in chartset:
#                 break
#             chartset.add(strs[j])
        
#         res = max(res, len(chartset))
#         return res

# strs = "zxyzxyz"
# print(lengthOfLongestSubstring(strs))    


#sliding Window
# time complexity O(n)
# space complexity O(m)

def lengthOfLongestSubstring(strs):
    charset = set()
    l = 0

    for r in range(len(strs)):
        while strs[r] in charset:
            charset.remove(strs[l])
            l += 1
        charset.add(strs[r])
        res = max(res, r - l+1)
    return res

