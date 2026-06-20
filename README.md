# 📚 Data Structures and Algorithms using Python

> A comprehensive learning resource for implementing common data structures and algorithms in Python

[![Python Version](https://img.shields.io/badge/python-3.6%2B-blue)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Contributions Welcome](https://img.shields.io/badge/contributions-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![GitHub Stars](https://img.shields.io/github/stars/ppant/DS-Algos-Python.svg?style=social)](https://github.com/ppant/DS-Algos-Python)

---

## 🎯 About This Repository

This repository was started in **2017** with a simple goal: to create a comprehensive, well-documented collection of Data Structures and Algorithms implementations in Python. Whether you're preparing for technical interviews, learning CS fundamentals, or just brushing up on your algo skills, this repo serves as a practical reference.

---

## 🤝 Contributing

This is an open-source learning project! See [CONTRIBUTING.md](CONTRIBUTING.md) for more details.

---

## 📖 Table of Contents

- [Getting Started](#getting-started)
- [Project Structure](#project-structure)
- [Data Structures](#data-structures)
  - [Arrays](#arrays)
  - [Linked Lists](#linked-lists)
  - [Stacks](#stacks)
  - [Queues](#queues)
  - [Deque](#deque)
  - [Trees](#trees)
- [Algorithms](#algorithms)
  - [Sorting](#sorting)
  - [Recursion & Dynamic Programming](#recursion--dynamic-programming)
  - [Graph Algorithms](#graph-algorithms)
- [Error Handling & Debugging](#error-handling--debugging)
- [Usage](#usage)
- [License](#license)

---

## 🚀 Getting Started

### Prerequisites
- Python 3.6 or higher

### Running Examples
```bash
python3 Arrays/AnagramCheckSortedSol.py
```

---

## 📁 Project Structure

```
.
├── Arrays/              # 🔤 Array-based problems
├── Deque/               # 🔄 Double-ended queue
├── ErrorHandling/       # ⚠️ Error handling examples
├── GraphAlgorithms/     # 🗺️ Graph traversals
├── LinkedLists/         # 🔗 Linked Lists
├── Queues/              # 📦 Queue implementations
├── Recursion/           # 🔀 Recursive problems & DP
├── Sorting/             # 📊 Sorting algorithms
├── Stacks/              # 📚 Stack implementations
└── Trees/               # 🌳 Tree structures
```

---

## 📊 Data Structures

### Arrays 🔤
- [Anagram Check](Arrays/): [Sorted](Arrays/AnagramCheckSortedSol.py) & [Manual](Arrays/AnagramCheckManualSol.py)
- [Array Pair Sum](Arrays/ArrayPairSumSol.py)
- [Find Missing Element](Arrays/): [XOR](Arrays/ArrayFindTheMissingElementXORSol.py), [Brute Force](Arrays/ArrayFindTheMissingElementBruteForceSol.py), [Hash Table](Arrays/ArrayFindTheMissingElementHashTableSol.py), & [Sum](Arrays/ArrayFindTheMissingElementSumSol.py)

### Linked Lists 🔗
- [Singly Linked List](LinkedLists/SinglyLinkedListImple.py) & [Doubly Linked List](LinkedLists/DoublyLinkedListImple.py)
- [Cycle Detection](LinkedLists/SinglyLinkedListCycleCheckImple.py)
- [Reverse Linked List](LinkedLists/LinkedListReversal.py)
- [Nth to Last Node](LinkedLists/LinkedListNthToLastNode.py)

### Stacks 📚
- [Stack Implementation](Stacks/StackImple.py)
- [Balanced Parentheses](Stacks/BalanceParenthesesCheckImple.py)

### Queues 📦
- [Queue Implementation](Queues/QueueImple.py)
- [Queue with Two Stacks](Queues/QueueWith2StacksImple.py)

### Deque 🔄
- [Deque Implementation](Deque/DequeImple.py)

### Trees 🌳
- [Binary Search Tree](Trees/BinarySearchTreesImple.py)
- [BST Validation](Trees/): [Sol 1](Trees/BinarySearchTreeCheckImpleSol1.py) & [Sol 2](Trees/BinarySearchTreeCheckImpleSol2.py)
- [Binary Search](Trees/): [Iterative](Trees/BinarySearchImple.py) & [Recursive](Trees/BinarySearchRecursiveImple.py)
- [Binary Heap](Trees/BinaryHeapImple.py)
- [Tree Traversals](Trees/TreeLevelOrderPrintImple.py)
- [Trim BST](Trees/TrimBinarySearchTreeImple.py)
- [Tree Representations](Trees/): [Nodes & Refs](Trees/TreeRepresentationWithNodesReferences.py) & [List of Lists](Trees/BuildTreeTest.py)

---

## ⚡ Algorithms

### Sorting 📊
- [Bubble Sort](Sorting/BubbleSortImple.py) - $O(n^2)$
- [Selection Sort](Sorting/SelectionSortImple.py) - $O(n^2)$
- [Insertion Sort](Sorting/InsertionSortImple.py) - $O(n^2)$
- [Shell Sort](Sorting/ShellSortImple.py) - $O(n^2)$
- [Merge Sort](Sorting/MergeSortImple.py) - $O(n \log n)$
- [Quick Sort](Sorting/QuickSortImple.py) - $O(n \log n)$

### Recursion & Dynamic Programming 🔀
- [Fibonacci](Recursion/): [Iterative](Recursion/FibonacciSeqIterative.py), [Recursive](Recursion/FibonacciSeqRecursion.py), & [DP](Recursion/FibonacciSeqDynamic.py)
- [Coin Change](Recursion/): [Recursive](Recursion/CoinChangeProblemRecursion.py) & [DP](Recursion/CoinChangeProblemDynamic.py)
- [String Operations](Recursion/): [Reverse](Recursion/RecursionReverseStr.py) & [Permutations](Recursion/RecursionStrPermutation.py)
- [Math](Recursion/): [Cumulative Sum](Recursion/RecursionCumulativeSum.py) & [Sum of Digits](Recursion/RecursionSumOfDigits.py)
- [Word Split](Recursion/RecursionWordSplit.py)

### Graph Algorithms 🗺️
- [Adjacency List](GraphAlgorithms/AdjacencyListGraphImple.py)
- [BFS (Word Ladder)](GraphAlgorithms/BFS.py)
- [DFS General](GraphAlgorithms/DFSGeneral.py)
- [Knight's Tour](GraphAlgorithms/): [Graph Gen](GraphAlgorithms/TheKnightsTourProblem.py) & [DFS Sol](GraphAlgorithms/DFSImpleTheKnightsTourProblem.py)
- [Word Ladder Graph](GraphAlgorithms/WordLadderProblem.py)

---

## ⚠️ Error Handling & Debugging

- [Error and Exceptions](ErrorHandling/ErrorExceptions.py)

---

## 📖 Usage
```bash
python3 Sorting/BubbleSortImple.py
```

---

## 📄 License
MIT License. Copyright (c) 2017 - 2026 Pradeep K. Pant
