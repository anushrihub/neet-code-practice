#time complexity O(n * n)
#space complexity O(n)

# def brutforce_consecutive(nums):
#     res = 0
#     store = set(nums)

#     for num in nums:
#         streak, curr = 0, num
#         while curr in store:
#             streak += 1
#             curr += 1
            
#         res = max(res, streak)

#     return res

# nums = [100,4,200,1,3,2] 
# print(brutforce_consecutive(nums))

# time complexity O(n)
# space complexity O(n)

def longest_consecutive(nums):
    res = 0
    store = set(nums)

    for num in store:
        if (num - 1) not in store:
            streak = 0
            curr = num
            while curr in store:
                streak += 1
                curr +=1
            res = max(res, streak)
    return res

nums =  [2,3,8,7,9,10]
print(longest_consecutive(nums))

