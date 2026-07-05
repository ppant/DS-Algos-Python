# Implement the function using dynamic programming by using a cache to store results (memoization).
# memoization + recursion = dynamic programming
# Author: Pradeep K. Pant, ppant@cpan.org

# Implement fibonacci_dynamic
def fibonacci_dynamic(n, cache=None):
    """
    Finds the n-th Fibonacci number using dynamic programming (memoization).
    :param n: The position in the Fibonacci sequence.
    :param cache: Optional cache dictionary for memoization.
    :return: The n-th Fibonacci number.
    """
    if cache is None:
        cache = {}

    # Base Case
    if n == 0 or n == 1:
        return n

    # Check cache if already val of n present
    if n in cache:
        return cache[n]

    # Recursive call to and keep setting cache
    cache[n] = fibonacci_dynamic(n - 1, cache) + fibonacci_dynamic(n - 2, cache)
    return cache[n]

# Test
if __name__ == "__main__":
    # We'll try to find the 9th no in the fibonacci sequence which is 34
    # 0, 1, 1, 2, 3, 5, 8, 13, 21, 34
    n_test = 9
    print(f"The {n_test}th Fibonacci number is: {fibonacci_dynamic(n_test)}")

    # Large value to test performance and avoidance of fixed-size global cache
    n_large = 50
    print(f"The {n_large}th Fibonacci number is: {fibonacci_dynamic(n_large)}")
