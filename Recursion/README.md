# Recursion

This directory contains Python implementations of problems solved using recursion and dynamic programming.

## Contents

### Fibonacci Sequence
- [Fibonacci (Iterative)](FibonacciSeqIterative.py): Iterative implementation. Complexity: $O(n)$ time, $O(1)$ space.
- [Fibonacci (Recursive)](FibonacciSeqRecursion.py): Simple recursive implementation. Complexity: $O(2^n)$ time.
- [Fibonacci (Dynamic Programming)](FibonacciSeqDynamic.py): Optimized Fibonacci using memoization. Complexity: $O(n)$ time, $O(n)$ space.

### Coin Change Problem
- [Coin Change (Recursive)](CoinChangeProblemRecursion.py): Basic recursive solution. Complexity: Exponential.
- [Coin Change (Dynamic Programming)](CoinChangeProblemDynamic.py): Optimized solution using dynamic programming. Complexity: $O(n \cdot m)$ where $n$ is the amount and $m$ is the number of coins.

### Other Recursive Problems
- [Cumulative Sum](RecursionCumulativeSum.py): Computes the cumulative sum from 0 to $n$ recursively. Complexity: $O(n)$.
- [Reverse a String](RecursionReverseStr.py): Reverses a string using recursion. Complexity: $O(n)$.
- [String Permutations](RecursionStrPermutation.py): Generates all possible permutations of a given string. Complexity: $O(n!)$.
- [Sum of Digits](RecursionSumOfDigits.py): Calculates the sum of all individual digits in an integer recursively. Complexity: $O(\log_{10} n)$.
- [Word Split](RecursionWordSplit.py): Determines if a string can be split into words from a given list. Complexity: $O(n^2)$ with DP.
