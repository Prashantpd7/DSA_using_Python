# Best Time to Buy and Sell Stock (LeetCode 121, Easy)
# Date: 2026-12-21
# One buy then one sell; maximise profit, or 0 if prices only fall.


def max_profit(prices: list[int]) -> int:
    """Track the cheapest price seen so far and the best profit."""
    min_price = float("inf")
    best = 0
    for price in prices:
        min_price = min(min_price, price)
        best = max(best, price - min_price)
    return best


if __name__ == "__main__":
    print(max_profit([7, 1, 5, 3, 6, 4]))  # 5
    print(max_profit([7, 6, 4, 3, 1]))     # 0
