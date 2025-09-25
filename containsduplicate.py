# nums = [1,2,3,4]
# output False

# nums = [1,2,2,3]
# output True

# solution:1
# time complexity: O(n2)
# def containsduplicate(nums):
#     for i in range(len(nums)):
#         for j in range(i+1, len(nums)):
#             if nums[i] == nums[j]:
#                 print(True)
#     else:
#         print(False)

# nums = [1,2,2,4]
# containsduplicate(nums)

# solution:2
# time complexity:O(n log n)
# def containsduplicate(nums):
#     nums.sort()
#     for i in range(1, len(nums)):
#         if nums[i] == nums[i-1]:
#             print(True)
#     else:
#         print(False)

# nums = [1,2,3,4]
# containsduplicate(nums)

# solution:3
# time complexity:O(n)
# def hashmap(nums):
#     hashset = set()
#     for i in nums:
#         if i in hashset:
#             print(True)
#         hashset.add(i)
#     print(True)

# nums = [1,2,3,4]
# hashmap(nums)

# solution:4
# time complexity:O(n)
def hashmap(nums):
    hashmap = set()
    hashmap.update(nums)
    if len(nums) == len(hashmap):
        print(True)
    else:
        print(False)

nums = [1,2,3,4]
hashmap(nums)