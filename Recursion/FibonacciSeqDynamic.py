# Implement the function using dynamic programming by using a cache to store results (memoization).
# memoization + recursion = dynamic programming
# Author: Pradeep K. Pant, ppant@cpan.org

# Implement fibonacci_dynamic using an internal cache for memoization
def fibonacci_dynamic(n, cache=None):
    if cache is None:
        cache = {}

    # Base Case
    if n == 0 or n == 1:
        return n

    # Check cache if already val of n present
    if n in cache:
        return cache[n]

    # Recursive call and store result in cache
    cache[n] = fibonacci_dynamic(n - 1, cache) + fibonacci_dynamic(n - 2, cache)
    return cache[n]

# Test
# Finding the 9th number in the fibonacci sequence which is 34
print(fibonacci_dynamic(9))
# 0, 1, 1, 2, 3, 5, 8, 13, 21, 34
# The recursive-memoization solution is exponential time Big-O , with O(n)
