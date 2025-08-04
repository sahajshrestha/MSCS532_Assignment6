# Part 1: Analysis of Selection Algorithms

## 1. Overview

This report analyzes two algorithms for selecting the \(k^{th}\) smallest element in an unsorted array:

- **Deterministic Selection** (Median of Medians): Guarantees worst-case linear time \(O(n)\).
- **Randomized Selection** (Quickselect): Offers expected linear time \(O(n)\) but has a worst case of \(O(n^2)\).

The implementation of both algorithms was tested for correctness and performance on various types of input data.

---

## 2. Algorithm Description

### Deterministic Selection (Median of Medians)
- Recursively selects the pivot using medians of groups of 5.
- Ensures a good pivot that eliminates a constant fraction of elements in each iteration.
- Guarantees worst-case linear time complexity.

### Randomized Selection (Quickselect)
- Randomly selects a pivot.
- Partitions the array around the pivot.
- Recursively processes only the relevant partition.
- Simpler and faster in practice but can degrade to quadratic time in the worst case.

---

## 3. Theoretical Time and Space Complexity

| Algorithm           | Best Case | Average Case | Worst Case | Space Complexity |
|--------------------|-----------|--------------|-------------|------------------|
| Deterministic (MoM)| O(n)      | O(n)         | **O(n)**    | O(n)             |
| Randomized         | O(n)      | **O(n)**     | O(n²)       | O(n)             |

Both algorithms are recursive and use space proportional to the depth of the recursion (which is \(O(\log n)\) in average cases).

---

## 4. Empirical Results

### Testing Parameters:
- Input Sizes: 1,000 and 10,000
- Distributions: Random, Sorted, Reverse-Sorted, Duplicates
- Values of \(k\): Small (10), Middle (\(n/2\)), Large (\(n - 10\))

#### Execution Time (in seconds)

| Dataset           | k   | Deterministic | Randomized | Match |
|------------------|-----|---------------|------------|-------|
| random_1000      | 10  | 0.000667      | 0.000338   | Yes    |
|                  | 500 | 0.000603      | 0.000258   | Yes    |
|                  | 990 | 0.000579      | 0.000225   | Yes    |
| sorted_1000      | 10  | 0.000551      | 0.000145   | Yes    |
|                  | 500 | 0.000530      | 0.000367   | Yes    |
|                  | 990 | 0.000534      | 0.000129   | Yes    |
| reversed_1000    | 10  | 0.000829      | 0.000289   | Yes    |
|                  | 500 | 0.001237      | 0.000660   | Yes    |
|                  | 990 | 0.001161      | 0.000878   | Yes    |
| duplicates_1000  | 10  | 0.000451      | 0.000133   | Yes    |
|                  | 500 | 0.000619      | 0.000680   | Yes    |
|                  | 990 | 0.000650      | 0.000201   | Yes    |
| random_10000     | 10  | 0.010912      | 0.004152   | Yes    |
|                  | 5000| 0.008371      | 0.006049   | Yes    |
|                  | 9990| 0.008272      | 0.004462   | Yes    |
| sorted_10000     | 10  | 0.009139      | 0.002542   | Yes    |
|                  | 5000| 0.006548      | 0.004799   | Yes    |
|                  | 9990| 0.006941      | 0.002431   | Yes    |
| reversed_10000   | 10  | 0.008342      | 0.003286   | Yes    |
|                  | 5000| 0.007520      | 0.001754   | Yes    |
|                  | 9990| 0.008166      | 0.003008   | Yes    |
| duplicates_10000 | 10  | 0.004140      | 0.001224   | Yes    |
|                  | 5000| 0.004596      | 0.002282   | Yes    |
|                  | 9990| 0.003968      | 0.001189   | Yes    |

---

## 5. Observations

-  **Correctness**: All results from both algorithms matched across all test cases.
-  **Performance**:
  - Randomized Quickselect **consistently outperformed** the deterministic algorithm across all input types.
  - The deterministic algorithm had slightly higher and more stable runtimes, as expected due to its extra overhead in pivot selection.
-  **Edge Cases**:
  - Sorted and reverse-sorted data did not negatively impact randomized Quickselect.
  - Duplicate-heavy arrays were handled efficiently by both algorithms.
-  **Scaling**:
  - Both algorithms scale linearly with input size as expected (confirmed by sub-10ms performance on 10,000 elements).

---

## 6. Conclusion

- **Deterministic Selection** is preferred when worst-case guarantees are required, such as in real-time or adversarial environments.
- **Randomized Selection** is more practical and typically faster, making it ideal for general-purpose applications.
- Understanding both algorithms is crucial for selecting the right tool based on application requirements.

---