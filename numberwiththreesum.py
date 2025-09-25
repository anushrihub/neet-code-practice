# time complexity O(n2)
# space complexity O(n) extra space depending on the sorting algorithm
# O(m) space for the output list
#i/p : nums = [-1,0,1,2,-1,-4]
#o/p : [[-1, -1, 2], [-1, 0, 1]]

def threesum(nums):
    res = []
    nums.sort()

    for i, a in enumerate(nums):
        if a > 0: #Once a becomes positive, no triplet can sum to 0 because all values are sorted. Terminate the once this condition occur
            break
        if i > 0 and a == nums[i - 1]: # This skips duplicate values for 'a' a to avoid duplicate triplets in the result. It skips this iteration and proceed to next
            continue  # i > 0 checks, we don’t access an out-of-bounds index like nums[-1]
        l, r = i + 1, len(nums) - 1
        while l < r:
            # We stop the loop when l and r meet or cross because:
            # a. After they cross, there are no more unique pairs to check for that specific a.
            # b. Continuing would start checking the same or already-processed combinations.

            threesome = a + nums[l] + nums[r] 
            if threesome > 0: # After this condition, the control goes to the   while l < r: line
                r -= 1
            elif threesome < 0: # After this condition, the control goes to the   while l < r: line
                l += 1
            else:
                res.append([a, nums[l], nums[r]])
                l += 1 # After recording a triplet, move both pointers.
                r -= 1 # To avoid duplicate, we move r pointer as well
                while nums[l] == nums[l-1] and l < r: # This skips duplicate values for second number in triplet
                    l += 1
    print(res)
    # return(res)

nums = [-1,0,1,2,-1,-4]            
threesum(nums)