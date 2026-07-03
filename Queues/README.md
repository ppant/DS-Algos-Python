# Queues

This directory contains Python implementations of the Queue data structure.

## Contents

- [Queue Implementation](QueueImple.py): Basic implementation of a FIFO queue using a Python list.
  - `enqueue`: $O(n)$ (due to `insert(0)`)
  - `dequeue`: $O(1)$ (using `pop()`)
- [Queue with Two Stacks](QueueWith2StacksImple.py): Implementation of a queue using two stacks. Amortized Time Complexity for both `enqueue` and `dequeue`: $O(1)$
