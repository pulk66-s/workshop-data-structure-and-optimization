# 🎯 Complexity Cheat Sheet

## Quick Reference for Time and Space Complexity

---

## Data Structure Operations

| Data Structure | Access | Search | Insert | Delete | Space |
|----------------|--------|--------|--------|--------|-------|
| **Array** | O(1) | O(n) | O(n) | O(n) | O(n) |
| **Dynamic Array** | O(1) | O(n) | O(1)* | O(n) | O(n) |
| **Singly-Linked List** | O(n) | O(n) | O(1)** | O(1)** | O(n) |
| **Doubly-Linked List** | O(n) | O(n) | O(1)** | O(1)** | O(n) |
| **Stack** | O(n) | O(n) | O(1) | O(1) | O(n) |
| **Queue** | O(n) | O(n) | O(1) | O(1) | O(n) |
| **Skip List** | O(log n) | O(log n) | O(log n) | O(log n) | O(n log n) |
| **Hash Table** | N/A | O(1)* | O(1)* | O(1)* | O(n) |
| **Binary Search Tree** | O(log n)* | O(log n)* | O(log n)* | O(log n)* | O(n) |
| **AVL Tree** | O(log n) | O(log n) | O(log n) | O(log n) | O(n) |
| **Red-Black Tree** | O(log n) | O(log n) | O(log n) | O(log n) | O(n) |
| **B-Tree** | O(log n) | O(log n) | O(log n) | O(log n) | O(n) |
| **Splay Tree** | O(log n)* | O(log n)* | O(log n)* | O(log n)* | O(n) |
| **Trie** | O(k) | O(k) | O(k) | O(k) | O(n*k) |
| **Heap (Binary)** | O(n) | O(n) | O(log n) | O(log n) | O(n) |
| **Fibonacci Heap** | O(1) | O(n) | O(1) | O(log n)* | O(n) |
| **Disjoint Set** | N/A | O(α(n)) | O(α(n)) | N/A | O(n) |

*Amortized or average case
**At head/tail or with pointer to node
k = key length, α(n) = inverse Ackermann (effectively constant)

---

## Graph Representations

| Representation | Space | Add Vertex | Add Edge | Check Edge | Get Neighbors |
|----------------|-------|------------|----------|------------|---------------|
| **Adjacency List** | O(V+E) | O(1) | O(1) | O(degree(V)) | O(degree(V)) |
| **Adjacency Matrix** | O(V²) | O(V²) | O(1) | O(1) | O(V) |
| **Edge List** | O(E) | O(1) | O(1) | O(E) | O(E) |

V = vertices, E = edges

---

## Sorting Algorithms

| Algorithm | Best | Average | Worst | Space | Stable | Method |
|-----------|------|---------|-------|-------|--------|--------|
| **Bubble Sort** | O(n) | O(n²) | O(n²) | O(1) | Yes | Exchange |
| **Selection Sort** | O(n²) | O(n²) | O(n²) | O(1) | No | Selection |
| **Insertion Sort** | O(n) | O(n²) | O(n²) | O(1) | Yes | Insertion |
| **Merge Sort** | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes | Divide & Conquer |
| **Quick Sort** | O(n log n) | O(n log n) | O(n²) | O(log n) | No | Divide & Conquer |
| **Heap Sort** | O(n log n) | O(n log n) | O(n log n) | O(1) | No | Selection |
| **Counting Sort** | O(n+k) | O(n+k) | O(n+k) | O(k) | Yes | Non-comparison |
| **Radix Sort** | O(d(n+k)) | O(d(n+k)) | O(d(n+k)) | O(n+k) | Yes | Non-comparison |
| **Bucket Sort** | O(n+k) | O(n+k) | O(n²) | O(n) | Yes | Distribution |
| **Timsort** | O(n) | O(n log n) | O(n log n) | O(n) | Yes | Hybrid |

k = range of input, d = number of digits

---

## Search Algorithms

| Algorithm | Data Structure | Time | Space | Notes |
|-----------|---------------|------|-------|-------|
| **Linear Search** | Array | O(n) | O(1) | Unsorted data |
| **Binary Search** | Sorted Array | O(log n) | O(1) | Must be sorted |
| **Jump Search** | Sorted Array | O(√n) | O(1) | Block-based |
| **Interpolation Search** | Sorted Array | O(log log n)* | O(1) | Uniformly distributed |
| **Exponential Search** | Sorted Array | O(log n) | O(1) | Unbounded search |
| **Fibonacci Search** | Sorted Array | O(log n) | O(1) | Divide using Fibonacci |

*Average case

---

## Graph Algorithms

| Algorithm | Time | Space | Use Case |
|-----------|------|-------|----------|
| **BFS** | O(V+E) | O(V) | Shortest path (unweighted) |
| **DFS** | O(V+E) | O(V) | Topological sort, cycles |
| **Dijkstra** | O((V+E) log V) | O(V) | Shortest path (non-negative) |
| **Bellman-Ford** | O(VE) | O(V) | Shortest path (negative OK) |
| **Floyd-Warshall** | O(V³) | O(V²) | All-pairs shortest path |
| **A*** | O(E) | O(V) | Heuristic shortest path |
| **Kruskal's MST** | O(E log E) | O(V) | Minimum spanning tree |
| **Prim's MST** | O(E log V) | O(V) | Minimum spanning tree |
| **Topological Sort** | O(V+E) | O(V) | DAG ordering |
| **Tarjan's SCC** | O(V+E) | O(V) | Strongly connected components |
| **Kosaraju's SCC** | O(V+E) | O(V) | Strongly connected components |

---

## String Algorithms

| Algorithm | Time | Space | Use Case |
|-----------|------|-------|----------|
| **Brute Force** | O(nm) | O(1) | Simple pattern matching |
| **KMP** | O(n+m) | O(m) | Pattern matching |
| **Rabin-Karp** | O(n+m)* | O(1) | Multiple pattern matching |
| **Boyer-Moore** | O(n/m)* | O(m) | Fast pattern matching |
| **Z-Algorithm** | O(n+m) | O(n+m) | Pattern matching |
| **Suffix Array** | O(n log n) | O(n) | Multiple queries |
| **Trie** | O(k) | O(n*k) | Prefix operations |
| **Aho-Corasick** | O(n+m+z) | O(m*k) | Multiple patterns |

n = text length, m = pattern length, k = alphabet size, z = number of matches

---

## Dynamic Programming Patterns

| Problem Type | Example | Time | Space |
|--------------|---------|------|-------|
| **Linear DP** | Fibonacci | O(n) | O(n) or O(1) |
| **2D DP** | Longest Common Subsequence | O(nm) | O(nm) or O(n) |
| **Knapsack** | 0/1 Knapsack | O(nW) | O(nW) or O(W) |
| **Interval DP** | Matrix Chain Multiplication | O(n³) | O(n²) |
| **Tree DP** | Diameter of Tree | O(n) | O(n) |
| **State Machine** | Stock Trading | O(n) | O(1) |
| **Bitmask DP** | Traveling Salesman | O(n²*2ⁿ) | O(n*2ⁿ) |

---

## Common Complexity Classes

### Time Complexity

| Class | Name | Example |
|-------|------|---------|
| **O(1)** | Constant | Array access, hash lookup |
| **O(log log n)** | Double logarithmic | Interpolation search (average) |
| **O(log n)** | Logarithmic | Binary search |
| **O(√n)** | Square root | Jump search |
| **O(n)** | Linear | Linear search, array traversal |
| **O(n log n)** | Linearithmic | Efficient sorting (merge, heap) |
| **O(n²)** | Quadratic | Nested loops, simple sorts |
| **O(n³)** | Cubic | Triple nested loops |
| **O(2ⁿ)** | Exponential | Subset generation |
| **O(n!)** | Factorial | Permutation generation |

### Growth Comparison (n = 20)

| Complexity | Operations |
|------------|------------|
| O(1) | 1 |
| O(log n) | ~4 |
| O(n) | 20 |
| O(n log n) | ~86 |
| O(n²) | 400 |
| O(2ⁿ) | 1,048,576 |
| O(n!) | 2,432,902,008,176,640,000 |

---

## Space Complexity Patterns

| Pattern | Example | Auxiliary Space |
|---------|---------|-----------------|
| **In-place** | Bubble sort | O(1) |
| **Single array** | Merge sort | O(n) |
| **Memoization** | Fibonacci DP | O(n) |
| **Adjacency list** | Graph | O(V+E) |
| **Adjacency matrix** | Dense graph | O(V²) |
| **Call stack** | Recursion depth d | O(d) |

---

## Optimization Techniques

| Technique | Time Impact | Space Impact | Use When |
|-----------|-------------|--------------|----------|
| **Memoization** | ÷ exponential factor | + O(states) | Overlapping subproblems |
| **Tabulation** | ÷ exponential factor | + O(states) | Bottom-up DP |
| **Hash Table** | ÷ n to constant | + O(n) | Fast lookup needed |
| **Two Pointers** | ÷ 2 | None | Sorted array problems |
| **Sliding Window** | ÷ n | None | Subarray problems |
| **Binary Search** | ÷ log n | None | Sorted search space |
| **Greedy** | Often optimal | Minimal | Greedy choice property |
| **Union-Find** | Nearly constant | O(n) | Connectivity queries |

---

## Best/Average/Worst Case Scenarios

### Quick Sort
- **Best**: O(n log n) - Pivot always median
- **Average**: O(n log n) - Random pivot
- **Worst**: O(n²) - Already sorted, bad pivot

### Binary Search Tree
- **Best**: O(log n) - Balanced tree
- **Average**: O(log n) - Random insertions
- **Worst**: O(n) - Skewed tree (sorted insertions)

### Hash Table
- **Best**: O(1) - No collisions
- **Average**: O(1) - Low load factor
- **Worst**: O(n) - All keys hash to same bucket

---

## Amortized Analysis

| Operation | Per-Operation | Amortized | Reason |
|-----------|---------------|-----------|--------|
| **Dynamic Array Append** | O(1) or O(n) | O(1) | Doubling strategy |
| **Stack with Multi-Pop** | O(k) | O(1) | Each element popped once |
| **Union-Find** | O(log n) | O(α(n)) | Path compression |
| **Splay Tree** | O(n) | O(log n) | Self-adjusting |

---

## Common Big O Mistakes

### ❌ Wrong
```python
# Claiming O(n) when nested
for i in range(n):
    for j in range(i):  # This is O(n²)!
        print(i, j)
```

### ✅ Correct
- Total iterations: 0+1+2+...+(n-1) = n(n-1)/2 = O(n²)

### ❌ Wrong
```python
# Ignoring hidden complexity
for item in array:
    if item in list:  # O(n) lookup!
        # ...
# Total: O(n²), not O(n)
```

### ✅ Correct
- Use `set` for O(1) membership: O(n) total

---

## Quick Decision Tree

```
Need fast access by index?
├─ Yes → Array
└─ No
    Need fast insert/delete at ends?
    ├─ Yes → Deque / Linked List
    └─ No
        Need sorted order?
        ├─ Yes → Balanced BST / Heap
        └─ No
            Need fast lookup by key?
            ├─ Yes → Hash Table
            └─ No
                Working with relationships?
                ├─ Yes → Graph
                └─ No → Consider requirements
```

---

## Memory Hierarchy (Access Time)

| Level | Size | Access Time |
|-------|------|-------------|
| **CPU Register** | Bytes | < 1 ns |
| **L1 Cache** | KB | ~1 ns |
| **L2 Cache** | MB | ~4 ns |
| **L3 Cache** | MB | ~10 ns |
| **RAM** | GB | ~100 ns |
| **SSD** | TB | ~100 μs |
| **HDD** | TB | ~10 ms |

**Key Insight**: Array (contiguous) is cache-friendly, Linked List is not!

---

## Practice Problems by Complexity

### O(1) - Constant
- Hash table insert/lookup
- Stack push/pop
- Array access

### O(log n) - Logarithmic
- Binary search
- Balanced tree operations
- Heap insert/delete

### O(n) - Linear
- Array traversal
- Linear search
- Finding max/min

### O(n log n) - Linearithmic
- Merge sort
- Heap sort
- Quick sort (average)

### O(n²) - Quadratic
- Bubble sort
- Selection sort
- Nested iteration

---

## Interview Tips

1. **Always state assumptions** about input
2. **Start with brute force**, then optimize
3. **Discuss tradeoffs**: time vs space
4. **Test with examples**: small, large, edge cases
5. **Explain your Big O analysis**

---

**Quick Reference Complete! 🎯**

Print this and keep it handy while solving problems!
