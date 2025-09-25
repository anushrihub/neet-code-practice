# time complexity O(n)
# space complexity O(1)

def maxprofit(prices):
    maxp = 0

    l, r = 0, 1
    while r < len(prices):
        if prices[l] < prices[r]:
            profit = prices[r] - prices[l]
            maxp = max(maxp, profit)
        else:
            l = r
        r += 1
    return maxp

prices = [10,1,5,6,7,1]
maxprofit(prices)
