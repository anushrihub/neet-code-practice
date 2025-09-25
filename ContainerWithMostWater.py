# time complexity O(n2)
# space complexity O(1)
# i/p:[1,7,2,5,4,7,3,6]
# o/p: 36

# def maxarea(height):
#     res = 0

#     for i in range(len(height)):
#         for j in range(i+1, len(height)):
#             res = max(res, min(height[i], height[j]) * (j - i))
#     return res --comment this for VS code output
#     print(res)

# height = [1,7,2,5,4,7,3,6]
# maxarea(height)

#two pointer solution
# time complexity O(n)
# space complexity O(1)
# i/p:[1,7,2,5,4,7,3,6]
# o/p: 36

# You start with the widest container (lines at the far left and right)

# We are taking min of heights because if the height is max then water would spill off

# At each step, move the shorter of the two lines inward, hoping to find a taller line that might make a larger area

# You always keep track of the maximum area found so far

def maxarea(height):
    res = 0 
    l , r = 0, len(height)-1
    
    while l < r:
        res = max(res, min(height[l], height[r]) * (r - l))

        if height[l] <= height[r]:
            l += 1
        else:
            r -=1
    # return res
    print(res)

height = [1,7,2,5,4,7,3,6]
maxarea(height)