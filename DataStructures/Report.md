# Part 2: Implementation and Testing of Core Data Structures

## Objective

The goal of Part 2 is to implement and test foundational data structures—arrays and matrices, stacks and queues, and singly linked lists—in Python. These structures form the backbone of many algorithms and applications in computer science.

---

## 1. Array Implementation

### Operations Tested
- **Insert**: Added elements `10`, `20`, and `30`
- **Access**: Accessed index `1`, which returned `20`
- **Delete**: Deleted element at index `0`

### Observations
- Array successfully handled dynamic insertion and deletion.
- Access by index returned expected value.
- After deleting index `0`, the array shifted correctly to `[20, 30]`.

---

## 2. Stack (Array-Based)

### Operations Tested
- **Push**: Elements `5`, `9`, and `3` were pushed
- **Pop**: Elements were popped in LIFO order
- **Is_Empty**: Checked for emptiness after popping all elements

### Observations
- Stack followed Last-In-First-Out (LIFO) behavior.
- Elements popped in reverse order: `3`, `9`, `5`.
- `is_empty()` returned `False` before the final pop and `True` after all elements were removed.

---

## 3. Queue (Array-Based)

### Operations Tested
- **Enqueue**: Elements `3`, `7`, and `1` were added
- **Dequeue**: Elements were removed in FIFO order
- **Is_Empty**: Checked before and after final dequeue

### Observations
- Queue followed First-In-First-Out (FIFO) behavior.
- Elements dequeued in order: `3`, `7`, `1`.
- `is_empty()` correctly returned `True` when the queue became empty.

---

## 4. Singly Linked List

### Operations Tested
- **Insert**: Added `10`, `20`, and `30` to the head
- **Traverse**: Displayed contents in correct order
- **Delete**: Removed `20`, then `30`, then `10`

### Observations
- Elements inserted at head resulted in list: `30 -> 20 -> 10`
- Deletion handled properly for middle, head, and tail nodes.
- Final list was empty after all deletions.

---

## Conclusion

All data structures were implemented and tested successfully:

- Arrays supported dynamic operations and indexing.
- Stack and Queue performed as expected using LIFO and FIFO mechanisms.
- Linked list managed dynamic node insertion, traversal, and deletion accurately.

These implementations establish a reliable foundation for more advanced data structures and algorithmic work in future assignments.
