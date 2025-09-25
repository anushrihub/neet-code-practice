# Input: ["neet","code","love","you"]

# Encode Output:["4#neet4#code4#love3#you"]

# Decode Output: ["neet","code","love","you"]

#solution:1
#time complexity: O(m) for each encode and decode
# space complexity: O(m + n) for each encode and decode
# where m is the sum of lengths of all the strings and n is the number of strings
# def encode(strs):

#     res = ""

#     for s in strs:
#         res += str(len(s)) + '#' + s
#     return res

# strs = ["neet","code","love","you"]
# print(encode(strs))

def decode(strs):
    res = []
    i = 0
    while i < len(strs):
        j = i
        while strs[j] != '#':
            j += 1
        length = int(strs[i:j])
        i = j + 1
        j = i + length
        res.append(strs[i:j])
        i = j
    return res

strs = "4#neet4#code4#love3#you"
print(decode(strs))