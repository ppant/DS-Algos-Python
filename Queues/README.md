# Queues

This directory contains Python implementations of the Queue data structure.

## Contents

- [Queue Implementation](QueueImple.py): Basic FIFO (First-In-First-Out) queue implementation using a Python list. `enqueue` is $O(n)$ due to `insert(0)`, while `dequeue` is $O(1)$.
- [Queue with Two Stacks](QueueWith2StacksImple.py): Implementation of a queue using two stacks. Provides $O(1)$ amortized time for both `enqueue` and `dequeue`.
