# time complexity O(n + m log m)
def top_frequent_elements_with_get(lists : list, k : int):
    count = {}
    for num in lists:
        count[num] = 1 + count.get(num, 0)
    # print(count)
    top_frequent_element = []
    for key, value in count.items():
        top_frequent_element.append([value, key])
    # print(top_frequent_element)
    top_frequent_element.sort(reverse = True)
    # print(top_frequent_element)
    
    result = []
    for element in top_frequent_element[:k]:
        result.append(element[1])
    return result

nums = [1,2,4,2,3,3,4,3,5]
k = 3
print(top_frequent_elements_with_get(nums,k))


#time complexity O(n)
# def top_frequent_elements_bucketsort(nums, k):
#     count = {}
#     freq = [[] for i in range(len(nums)+1)]

#     for num in nums:
#         count[num] = 1 + count.get(num, 0)
    
#     for num, cnt in count.items():
#         freq[cnt].append(num)
    
#     res = []
#     for i in range(len(freq)-1, -1 , -1):
#         for num in freq[i]:
#             res.append(num)
#             if len(res) == k:
#                 return res
            
# nums = [1,2,4,2,3,3,4,3,5]
# k = 3
# print(top_frequent_elements_bucketsort(nums,k))            

