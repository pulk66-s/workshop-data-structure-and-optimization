# Data Structures Quick Reference Guide

## Complete List of Data Structures

### 1. Linear Data Structures

#### Arrays
- **Description**: Fixed-size, contiguous memory
- **Access**: O(1)
- **Search**: O(n)
- **Insert/Delete**: O(n)
- **Use Cases**: When you need random access and know size

#### Dynamic Arrays (Python lists)
- **Description**: Resizable arrays
- **Access**: O(1)
- **Append**: O(1) amortized
- **Insert/Delete**: O(n)
- **Use Cases**: General purpose, most common data structure

#### Linked Lists
**Singly Linked**:
- **Description**: Nodes with next pointer
- **Access**: O(n)
- **Insert at head**: O(1)
- **Insert at tail**: O(n) or O(1) with tail pointer
- **Use Cases**: Frequent insertions/deletions at beginning

**Doubly Linked**:
- **Description**: Nodes with next and prev pointers
- **Access**: O(n)
- **Insert/Delete**: O(1) if you have the node
- **Use Cases**: When bidirectional traversal needed

**Circular Linked**:
- **Description**: Last node points to first
- **Use Cases**: Round-robin scheduling, cyclic data

#### Stacks
- **Description**: LIFO (Last In, First Out)
- **Push**: O(1)
- **Pop**: O(1)
- **Peek**: O(1)
- **Use Cases**: Function calls, undo/redo, expression evaluation, DFS

#### Queues
- **Description**: FIFO (First In, First Out)
- **Enqueue**: O(1)
- **Dequeue**: O(1)
- **Use Cases**: BFS, task scheduling, buffering

#### Deques (Double-ended Queue)
- **Description**: Insert/delete from both ends
- **Operations**: O(1) at both ends
- **Use Cases**: Sliding window, palindrome checking

#### Priority Queue
- **Description**: Elements have priorities
- **Insert**: O(log n)
- **Extract-Min/Max**: O(log n)
- **Use Cases**: Dijkstra's algorithm, task scheduling, event-driven simulation

---

### 2. Tree Data Structures

#### Binary Trees
- **Description**: Each node has at most 2 children
- **Traversals**: Inorder, Preorder, Postorder - O(n)
- **Height**: O(log n) to O(n)

#### Binary Search Trees (BST)
- **Description**: Left < Parent < Right
- **Search/Insert/Delete**: O(log n) average, O(n) worst
- **Use Cases**: Ordered data, range queries

#### AVL Trees
- **Description**: Self-balancing BST
- **Height**: Always O(log n)
- **Operations**: O(log n) guaranteed
- **Use Cases**: Databases, when guaranteed performance needed

#### Red-Black Trees
- **Description**: Self-balancing with color property
- **Operations**: O(log n)
- **Use Cases**: Java TreeMap, C++ std::map

#### B-Trees
- **Description**: Multi-way search tree
- **Node capacity**: Multiple keys per node
- **Use Cases**: Databases, file systems

#### B+ Trees
- **Description**: B-tree variant with data only in leaves
- **Use Cases**: Database indexing

#### Tries (Prefix Trees)
- **Description**: Tree for storing strings
- **Search/Insert**: O(k) where k = key length
- **Use Cases**: Autocomplete, spell checker, IP routing

#### Segment Trees
- **Description**: For range queries
- **Query/Update**: O(log n)
- **Use Cases**: Range sum, range minimum, interval queries

#### Fenwick Trees (BIT)
- **Description**: Binary Indexed Tree
- **Operations**: O(log n)
- **Space**: O(n)
- **Use Cases**: Prefix sums, frequency tables

#### Suffix Trees
- **Description**: All suffixes of a string
- **Construction**: O(n)
- **Use Cases**: Pattern matching, longest common substring

---

### 3. Hash-Based Data Structures

#### Hash Tables
- **Description**: Key-value pairs with hash function
- **Average**: O(1) for all operations
- **Worst**: O(n)
- **Collision Resolution**: Chaining, open addressing
- **Use Cases**: Caching, dictionaries, counting

#### Hash Sets
- **Description**: Set of unique elements
- **Operations**: O(1) average
- **Use Cases**: Membership testing, removing duplicates

#### Hash Maps
- **Description**: Same as hash table
- **Use Cases**: Frequency counting, caching

#### Bloom Filters
- **Description**: Probabilistic set membership
- **Space**: Very efficient
- **False positives**: Possible
- **False negatives**: Impossible
- **Use Cases**: Web cache, spell checkers

---

### 4. Heap Data Structures

#### Binary Heap (Min/Max)
- **Description**: Complete binary tree
- **Insert**: O(log n)
- **Extract-Min/Max**: O(log n)
- **Peek**: O(1)
- **Build**: O(n)
- **Use Cases**: Priority queues, heap sort

#### Fibonacci Heap
- **Insert**: O(1) amortized
- **Extract-Min**: O(log n) amortized
- **Decrease-Key**: O(1) amortized
- **Use Cases**: Dijkstra, Prim's algorithm

#### Binomial Heap
- **Merge**: O(log n)
- **Use Cases**: When frequent merging needed

---

### 5. Graph Data Structures

#### Adjacency Matrix
- **Space**: O(V²)
- **Add Edge**: O(1)
- **Check Edge**: O(1)
- **Use Cases**: Dense graphs, quick edge lookup

#### Adjacency List
- **Space**: O(V + E)
- **Add Vertex**: O(1)
- **Add Edge**: O(1)
- **Use Cases**: Sparse graphs (most real-world graphs)

#### Edge List
- **Space**: O(E)
- **Use Cases**: Kruskal's algorithm

#### Directed Graphs
- **Description**: Edges have direction
- **Use Cases**: Dependencies, web links

#### Undirected Graphs
- **Description**: Bidirectional edges
- **Use Cases**: Social networks, road maps

#### Weighted Graphs
- **Description**: Edges have weights
- **Use Cases**: Shortest paths, minimum spanning trees

---

### 6. Specialized Data Structures

#### Disjoint Set (Union-Find)
- **Description**: Track connected components
- **Union**: O(α(n)) ≈ O(1)
- **Find**: O(α(n)) ≈ O(1)
- **Use Cases**: Kruskal's MST, network connectivity

#### Skip List
- **Description**: Probabilistic balanced structure
- **Operations**: O(log n) expected
- **Use Cases**: Alternative to balanced trees

#### Treap
- **Description**: Binary tree + heap property
- **Operations**: O(log n) expected
- **Use Cases**: Randomized BST

#### Splay Tree
- **Description**: Self-adjusting BST
- **Operations**: O(log n) amortized
- **Use Cases**: Caching (recently accessed become root)

#### Rope
- **Description**: Tree for string operations
- **Concatenation**: O(log n)
- **Use Cases**: Text editors

---

## Time Complexity Cheat Sheet

### Access/Search
```
O(1):    Array, Hash Table, Stack (peek), Queue (peek)
O(log n): BST (balanced), Binary Heap, Skip List
O(n):    Linked List, Unbalanced BST (worst)
```

### Insert/Delete
```
O(1):    Hash Table (average), Stack, Queue, Linked List (at head)
O(log n): Balanced BST, Heap, Skip List
O(n):    Array, Unbalanced BST (worst)
```

### Space Complexity
```
O(1):    Array (no extra), Stack, Queue
O(n):    Hash Table, BST, Heap, Most structures
O(V+E):  Adjacency List
O(V²):   Adjacency Matrix
```

---

## Optimization Techniques

### 1. Memoization
- **Technique**: Cache function results
- **Time**: Trades time for space
- **Use Cases**: Recursive algorithms (Fibonacci, DP)

### 2. Dynamic Programming
- **Technique**: Build solutions from subproblems
- **Approaches**: Top-down (memoization), Bottom-up (tabulation)
- **Use Cases**: Knapsack, longest common subsequence, edit distance

### 3. Greedy Algorithms
- **Technique**: Make locally optimal choices
- **Time**: Usually O(n log n) or better
- **Use Cases**: Huffman coding, Dijkstra's, activity selection

### 4. Divide and Conquer
- **Technique**: Break into subproblems
- **Examples**: Merge sort, quick sort, binary search

### 5. Two Pointers
- **Technique**: Use two pointers to scan data
- **Time**: O(n)
- **Use Cases**: Palindrome, sorted array problems

### 6. Sliding Window
- **Technique**: Maintain window over data
- **Time**: O(n)
- **Use Cases**: Substring problems, array sum

### 7. Backtracking
- **Technique**: Explore all possibilities with pruning
- **Use Cases**: N-Queens, Sudoku, permutations

### 8. Binary Search
- **Technique**: Halve search space
- **Time**: O(log n)
- **Use Cases**: Sorted data, optimization problems

---

## Algorithm Complexity Summary

### Sorting
- **Bubble Sort**: O(n²) - Simple but slow
- **Insertion Sort**: O(n²) - Good for small/nearly sorted
- **Selection Sort**: O(n²) - Simple but slow
- **Merge Sort**: O(n log n) - Stable, requires extra space
- **Quick Sort**: O(n log n) average, O(n²) worst - In-place
- **Heap Sort**: O(n log n) - In-place, not stable
- **Counting Sort**: O(n+k) - For integers in range
- **Radix Sort**: O(d(n+k)) - For integers
- **Bucket Sort**: O(n+k) - For uniformly distributed data

### Searching
- **Linear Search**: O(n)
- **Binary Search**: O(log n) - Requires sorted data
- **Jump Search**: O(√n) - Requires sorted data
- **Interpolation Search**: O(log log n) average - For uniformly distributed

### Graph Algorithms
- **BFS**: O(V + E) - Level-order, shortest path in unweighted
- **DFS**: O(V + E) - Topological sort, detect cycles
- **Dijkstra**: O((V + E) log V) - Shortest path (non-negative weights)
- **Bellman-Ford**: O(VE) - Shortest path (negative weights OK)
- **Floyd-Warshall**: O(V³) - All-pairs shortest path
- **Kruskal's MST**: O(E log E)
- **Prim's MST**: O(E log V)
- **Topological Sort**: O(V + E)

---

## When to Use What

### Fast Access Needed?
→ **Array** or **Hash Table**

### Frequent Insert/Delete at Beginning?
→ **Linked List** or **Deque**

### Maintain Sorted Order?
→ **BST** (balanced like AVL/Red-Black)

### Priority Processing?
→ **Heap** or **Priority Queue**

### Range Queries?
→ **Segment Tree** or **Fenwick Tree**

### String Matching/Prefix?
→ **Trie**

### Graph Relationships?
→ **Adjacency List** (sparse) or **Adjacency Matrix** (dense)

### Unique Elements?
→ **Hash Set**

### Key-Value Pairs?
→ **Hash Map**

### LIFO Order?
→ **Stack**

### FIFO Order?
→ **Queue**

### Connected Components?
→ **Union-Find**

---

## Big O Hierarchy (Fastest to Slowest)

1. **O(1)** - Constant
2. **O(log log n)** - Double logarithmic
3. **O(log n)** - Logarithmic
4. **O(√n)** - Square root
5. **O(n)** - Linear
6. **O(n log n)** - Linearithmic
7. **O(n²)** - Quadratic
8. **O(n³)** - Cubic
9. **O(2ⁿ)** - Exponential
10. **O(n!)** - Factorial

---

## Common Patterns

### 1. Sliding Window
```python
def sliding_window(arr, k):
    window_sum = sum(arr[:k])
    max_sum = window_sum
    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i-k]
        max_sum = max(max_sum, window_sum)
    return max_sum
```

### 2. Two Pointers
```python
def two_sum_sorted(arr, target):
    left, right = 0, len(arr) - 1
    while left < right:
        current = arr[left] + arr[right]
        if current == target:
            return (left, right)
        elif current < target:
            left += 1
        else:
            right -= 1
    return None
```

### 3. Fast/Slow Pointers
```python
def find_middle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```

### 4. Memoization
```python
def fibonacci(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fibonacci(n-1, memo) + fibonacci(n-2, memo)
    return memo[n]
```

---

## Space-Time Tradeoffs

| More Time → | ← More Space |
|-------------|--------------|
| No extra space | Hash all values |
| Linear scan | Precompute all |
| Recompute | Cache results |
| In-place | New structure |

**Rule of Thumb**: If you can afford O(n) space, many O(n²) problems become O(n).

---

## Final Tips

1. **Start Simple**: Don't optimize prematurely
2. **Profile First**: Measure before optimizing
3. **Consider Space**: Don't forget space complexity
4. **Edge Cases**: Empty, single element, duplicates
5. **Test Complexity**: Time your implementations
6. **Read the Requirements**: Understand constraints
7. **Know Your Tools**: Standard library is optimized
8. **Practice Patterns**: Master common techniques

---

**Happy Optimizing! 🚀**
