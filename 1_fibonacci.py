import time  # Import time module to measure execution time

# Iterative Fibonacci function
def fibonacci_iter(n):
    if n < 0:
        return -1, 1
    if n == 0 or n == 1:
        return n, 1
    steps = 0
    a = 0
    b = 1
    for i in range(2, n + 1):
        c = a + b
        a = b
        b = c
        steps += 1
    return c, steps + 1


# Recursive Fibonacci function
def fibonacci_recur(n):
    if n < 0:
        return -1, 1
    if n == 0 or n == 1:
        return n, 1
    fib1, steps1 = fibonacci_recur(n - 1)
    fib2, steps2 = fibonacci_recur(n - 2)
    return fib1 + fib2, steps1 + steps2 + 1


# ---- Main Program ----
if __name__ == '__main__':
    n = int(input("Enter a number: "))

    # Measure time for iterative approach
    start_iter = time.time()
    fib_iter, steps_iter = fibonacci_iter(n)
    end_iter = time.time()

    # Measure time for recursive approach
    start_recur = time.time()
    fib_recur, steps_recur = fibonacci_recur(n)
    end_recur = time.time()

    # Print results
    print("\n--- Iterative Approach ---")
    print(f"Fibonacci({n}) = {fib_iter}")
    print(f"Steps taken: {steps_iter}")
    print(f"Time taken: {end_iter - start_iter:.6f} seconds")

    print("\n--- Recursive Approach ---")
    print(f"Fibonacci({n}) = {fib_recur}")
    print(f"Steps taken: {steps_recur}")
    print(f"Time taken: {end_recur - start_recur:.6f} seconds")
