# Input: strs = ["act","pots","tops","cat","stop","hat"]

# Output: [["hat"],["act", "cat"],["stop", "pots", "tops"]]

# solution:1
# time complexity: O(n.n log n)
# from collections import defaultdict 
# def groupanagram(strs):

#     res = defaultdict(list)

#     for s in strs:
#         ressort = ''.join(sorted(s))
#         res[ressort].append(s)
#     return (list(res.values()))

# strs= ["act","pots","tops","cat","stop","hat"]
# print(groupanagram(strs))

# solution:2
# time complexity: O(n.n log n)
# from collections import defaultdict 
# def groupanagram(strs):
#     res = {}
#     for s in strs:
#         ressort = ''.join(sorted(s))
#         existing_list =  res.get(ressort,[])
#         existing_list.append(s)
#         res[ressort] = existing_list
#     return (list(res.values()))

# strs= ["act","pots","tops","cat","stop","hat"]
# print(groupanagram(strs))

# solution:3
# time complexity: O(m * n) where m is the number of string and n is the length of longest string
from collections import defaultdict 
def groupanagram(strs):
    res = defaultdict(list)
    for s in strs:
        count = [0] * 26
        for c in s: 
            # c means character in that word
            count[ord(c) - ord('a')] +=1
        res[tuple(count)].append(s)
    return (list(res.values()))

strs= ["act","pots","tops","cat","stop","hat"]
print(groupanagram(strs))    

