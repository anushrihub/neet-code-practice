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
#                  return True
#     return False

# nums = [1,2,2,4]
# print(containsduplicate(nums))

# solution:2
# time complexity:O(n log n)
# def containsduplicate(nums):
#     nums.sort()
#     for i in range(1, len(nums)):
#         if nums[i] == nums[i-1]:
#             return True
#         return False

# nums = [1,2,3,4]
# print(containsduplicate(nums))

# solution:3
# time complexity:O(n)
# def hashmap(nums):
#     hashset = set()
#     for i in nums:
#         if i in hashset:
#             return True
#         hashset.add(i)
#     return False

# nums = [1,2,3,4]
# print(hashmap(nums))

# solution:4
# time complexity:O(n)
def hashmap(nums):
    return len(set(nums)) < len(nums)

nums = [1,2,3,4]
print(hashmap(nums))