import heapq  # Import heapq module to use min-heap for priority queue

# Define the node class for Huffman tree
class node:
    def __init__(self, freq, symbol, left=None, right=None):
        self.freq = freq          # Frequency of the symbol(s)
        self.symbol = symbol      # Symbol(s) represented by this node
        self.left = left          # Left child
        self.right = right        # Right child
        self.huff = ""            # Huffman code assigned (0 or 1)

    # Overriding less than operator to make nodes comparable by frequency
    def __lt__(self, other):
        return self.freq < other.freq

# Function to traverse Huffman tree and print codes
def printNodes(node, val=""):
    newval = val + node.huff  # Add current node's huff value (0/1) to accumulated code
    if node.left:
        printNodes(node.left, newval)  # Traverse left subtree
    if node.right:
        printNodes(node.right, newval)  # Traverse right subtree
    else:
        # Leaf node reached, print symbol and its Huffman code
        print(f"{node.symbol} -> {newval}")

# List of symbols
chars = ["a", "b", "c", "d", "e", "f"]

# Corresponding frequencies
freqs = [5, 9, 12, 13, 16, 45]

# Create a list to hold nodes
nodes = []

# Step 1: Create leaf nodes for each character and push them to the min-heap
for i in range(len(chars)):
    heapq.heappush(nodes, node(freqs[i], chars[i]))

# Step 2: Build Huffman tree
while len(nodes) > 1:
    # Pop two nodes with the smallest frequency
    left = heapq.heappop(nodes)
    right = heapq.heappop(nodes)

    # Assign 0 to left edge, 1 to right edge
    left.huff = "0"
    right.huff = "1"

    # Create new internal node with frequency = sum of two nodes
    newnode = node(left.freq + right.freq, left.symbol + right.symbol, left, right)

    # Push the new node back to the heap
    heapq.heappush(nodes, newnode)

# Step 3: Print the Huffman codes for each symbol
printNodes(nodes[0])
