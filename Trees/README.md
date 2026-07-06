# Trees

This directory contains Python implementations of various tree-based data structures and algorithms.

## Contents

### Binary Search Trees (BST)
- [Binary Search Tree Implementation](BinarySearchTreesImple.py): A comprehensive implementation of a BST. Average complexity: $O(\log n)$, Worst-case: $O(n)$
- [Validate BST (Solution 1)](BinarySearchTreeCheckImpleSol1.py): Validates a BST using in-order traversal. Complexity: $O(n)$
- [Validate BST (Solution 2)](BinarySearchTreeCheckImpleSol2.py): Validates a BST using range checks. Complexity: $O(n)$
- [Trim a BST](TrimBinarySearchTreeImple.py): Trims a BST to a given range. Complexity: $O(n)$

### Search Algorithms
- [Binary Search (Iterative)](BinarySearchImple.py): Iterative binary search on a sorted list. Complexity: $O(\log n)$
- [Binary Search (Recursive)](BinarySearchRecursiveImple.py): Recursive binary search on a sorted list. Complexity: $O(\log n)$

### Heaps
- [Binary Heap Implementation](BinaryHeapImple.py): Implements a min-heap. `insert`: $O(\log n)$, `delMin`: $O(\log n)$

### Tree Representations & Traversals
- [Nodes and References Representation](TreeRepresentationWithNodesReferences.py): Class-based binary tree implementation.
- [List of Lists Representation](BuildTreeTest.py): Tree implementation using nested lists.
- [Tree Level Order Print](TreeLevelOrderPrintImple.py): BFS-based level order traversal. Complexity: $O(n)$
