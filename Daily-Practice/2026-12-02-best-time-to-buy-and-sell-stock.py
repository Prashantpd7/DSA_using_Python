# Daily Practice - 2026-12-02
# Problem: Best Time to Buy and Sell Stock (LeetCode 121, Easy)
# Find the maximum profit from buying once and selling once later.

def max_profit(prices):
    min_price = float("inf")
    best = 0
    for price in prices:
        if price < min_price:
            min_price = price
        elif price - min_price > best:
            best = price - min_price
    return best


if __name__ == "__main__":
    print(max_profit([7, 1, 5, 3, 6, 4]))  # 5
    print(max_profit([7, 6, 4, 3, 1]))    # 0
