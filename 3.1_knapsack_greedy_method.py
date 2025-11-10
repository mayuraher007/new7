# Class to store profit and weight of an item
class Item:
    def __init__(self, profit, weight):
        self.profit = profit   # Profit of the item
        self.weight = weight   # Weight of the item

# Function to calculate maximum value in knapsack
def fractionalKnapsack(w, arr):
    # Sort items by decreasing profit/weight ratio
    arr.sort(key=lambda x: x.profit / x.weight, reverse=True)
    
    finalValue = 0.0  # Initialize total value

    # Traverse the sorted list of items
    for item in arr:
        if w >= item.weight:  # If item can be fully added
            finalValue += item.profit
            w -= item.weight
        else:  # If only part of item can be added
            finalValue += item.profit * (w / item.weight)
            break  # Knapsack is full

    return finalValue

# ---- Main Program ----
if __name__ == "__main__":
    n = int(input("Enter number of items-\n"))
    arr = []

    # Input profit and weight for each item
    for i in range(n):
        profit = int(input("Enter profit of item " + str(i + 1) + "-\n"))
        weight = int(input("Enter weight of item " + str(i + 1) + "-\n"))
        arr.append(Item(profit, weight))

    w = int(input("Enter capacity of knapsack-\n"))

    # Call function and print result
    print("Maximum value in knapsack: ", fractionalKnapsack(w, arr))
