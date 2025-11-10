# Function to solve 0/1 Knapsack problem
def knapsack_01(n, values, weights, W):
    # Create DP table with dimensions (n+1) x (W+1), initialized to 0
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    # Fill the DP table
    for i in range(n + 1):
        for w in range(W + 1):
            if i == 0 or w == 0:
                dp[i][w] = 0  # Base case: 0 items or 0 capacity
            elif weights[i - 1] <= w:
                # Max of including the item or excluding it
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - weights[i - 1]] + values[i - 1])
            else:
                # Cannot include the item as it exceeds current capacity
                dp[i][w] = dp[i - 1][w]
    
    # Traceback to find selected items
    selected_items = []
    i, w = n, W
    while i > 0 and w > 0:
        if dp[i][w] != dp[i - 1][w]:
            selected_items.append(i - 1)  # Item i-1 is included
            w -= weights[i - 1]           # Reduce remaining capacity
        i -= 1

    return dp[n][W], selected_items

# ---- Main Program ----
if __name__ == "__main__":
    n = 3
    values = [60, 100, 120]   # Profits of items
    weights = [10, 20, 30]    # Weights of items
    W = 50                     # Maximum capacity of knapsack

    max_value, selected_items = knapsack_01(n, values, weights, W)

    # Print the result
    print("Maximum value:", max_value)
    print("Selected items:", selected_items)
