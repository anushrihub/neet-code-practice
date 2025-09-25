# Input: nums = [3,4,5,6], target = 7

# Output: [0,1]

# solution-1
#time complexity:O(n2)
# def twoSum(nums, target):
#     for i_index, i in enumerate(nums):
#         for j_index, j in enumerate(nums[i_index+1:],start = i_index+1):
#             if i + j == target:
#                 return ([i_index, j_index])
            
# nums = [3,4,5,6]
# target = 7
# print(twoSum(nums, target))

# solution-2
#time complexity:O(n2)
# The outer loop runs n times.
# The inner loop runs up to n - 1 times, then n - 2, etc.
#  This results in n(n - 1)/2 comparisons in total → O(n²).
# def twoSum(nums, target):
#     for i in range(len(nums)):
#         for j in range(i+1, len(nums)):
#             if nums[i] + nums[j] == target:
#                 return ([i, j])

# nums = [3,4,5,6]
# target = 7
# print(twoSum(nums, target))

# solution-3
#time complexity:O(1)
def hashmap(nums, target):
    prev = {}
    for element_index, element in enumerate(nums):
        diff = target - element
        if diff in prev:
            return ([prev[diff], element_index])
        else:
            prev[element] = element_index

nums = [3,4,5,6]
target = 7
print(hashmap(nums, target))

