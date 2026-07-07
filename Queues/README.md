# Queues

This directory contains Python implementations of Queues.

## Contents

- [Queue Implementation](QueueImple.py): Basic implementation of a queue (FIFO) using a Python list.
    - `enqueue(item)`: $O(n)$ due to `list.insert(0, item)`
    - `dequeue()`: $O(1)$ using `list.pop()`
- [Queue with Two Stacks](QueueWith2StacksImple.py): Implementation of a queue using two stacks.
    - `enqueue(item)`: Amortized $O(1)$
    - `dequeue()`: Amortized $O(1)$
