# Trees

This directory contains Python implementations of tree-based data structures and algorithms.

## Contents

### Binary Search Trees (BST)
- [Binary Search Tree Implementation](BinarySearchTreesImple.py): Comprehensive implementation of a BST. $O(\log n)$ average, $O(n)$ worst case.
- [Validate BST (Solution 1)](BinarySearchTreeCheckImpleSol1.py): Validates a BST using in-order traversal. $O(n)$
- [Validate BST (Solution 2)](BinarySearchTreeCheckImpleSol2.py): Validates a BST using range constraints. $O(n)$
- [Trim a BST](TrimBinarySearchTreeImple.py): Trims a BST to a given range $[min, max]$. $O(n)$

### Search Algorithms
- [Binary Search (Iterative)](BinarySearchImple.py): Iterative binary search on a sorted list. $O(\log n)$
- [Binary Search (Recursive)](BinarySearchRecursiveImple.py): Recursive binary search on a sorted list. $O(\log n)$

### Heaps
- [Binary Heap Implementation](BinaryHeapImple.py): Min-heap implementation using a list. $O(\log n)$ for insert/delete.

### Tree Representations & Traversals
- [Nodes and References Representation](TreeRepresentationWithNodesReferences.py): Class-based binary tree implementation.
- [List of Lists Representation](BuildTreeTest.py): Tree implementation using nested lists.
- [Tree Level Order Print](TreeLevelOrderPrintImple.py): Level-order traversal (BFS) of a binary tree. $O(n)$
