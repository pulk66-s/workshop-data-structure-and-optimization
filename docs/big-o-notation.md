# Big O Notation: Complete Guide

## 📖 Table of Contents
1. [What is Big O Notation?](#what-is-big-o-notation)
2. [Why Do We Need It?](#why-do-we-need-it)
3. [Common Time Complexities](#common-time-complexities)
4. [How to Calculate Big O](#how-to-calculate-big-o)
5. [Space Complexity](#space-complexity)
6. [Best, Average, and Worst Case](#best-average-and-worst-case)
7. [Rules for Calculating Big O](#rules-for-calculating-big-o)
8. [Examples and Practice](#examples-and-practice)

---

## What is Big O Notation?

**Big O notation** is a mathematical notation that describes the limiting behavior of a function when the argument tends toward a particular value or infinity. In computer science, it's used to classify algorithms according to how their run time or space requirements grow as the input size grows.

### Formal Definition

For functions $f(n)$ and $g(n)$:

$$f(n) = O(g(n))$$

means that there exist positive constants $c$ and $n_0$ such that:

$$0 \leq f(n) \leq c \cdot g(n) \text{ for all } n \geq n_0$$

In simpler terms: **Big O describes the upper bound of an algorithm's growth rate.**

---

## Why Do We Need It?

### 1. **Platform Independence**
- Algorithms run at different speeds on different computers
- Big O focuses on the growth rate, not actual time

### 2. **Scalability Analysis**
- How will your algorithm perform with 1,000 vs 1,000,000 items?
- Predict performance before implementation

### 3. **Algorithm Comparison**
- Compare different solutions objectively
- Choose the most efficient approach

### 4. **Optimization Decisions**
- Identify bottlenecks in your code
- Decide where optimization efforts will have the most impact

---

## Common Time Complexities

Listed from fastest to slowest:

### 1. **O(1) - Constant Time**
```
Time: ████
```
- Execution time doesn't depend on input size
- **Examples**: Array access, hash table lookup, simple calculations

```python
def get_first_element(array):
    return array[0]  # O(1)
```

### 2. **O(log n) - Logarithmic Time**
```
Time: ████████
```
- Halves the problem space with each step
- **Examples**: Binary search, balanced tree operations

```python
def binary_search(sorted_array, target):
    left, right = 0, len(sorted_array) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_array[mid] == target:
            return mid
        elif sorted_array[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1  # O(log n)
```

### 3. **O(n) - Linear Time**
```
Time: ████████████████
```
- Time grows proportionally with input size
- **Examples**: Linear search, array traversal

```python
def find_max(array):
    max_val = array[0]
    for num in array:  # O(n)
        if num > max_val:
            max_val = num
    return max_val
```

### 4. **O(n log n) - Linearithmic Time**
```
Time: ████████████████████████
```
- Common in efficient sorting algorithms
- **Examples**: Merge sort, quick sort (average), heap sort

```python
def merge_sort(array):
    if len(array) <= 1:
        return array
    mid = len(array) // 2
    left = merge_sort(array[:mid])
    right = merge_sort(array[mid:])
    return merge(left, right)  # O(n log n)
```

### 5. **O(n²) - Quadratic Time**
```
Time: ████████████████████████████████
```
- Nested loops over the input
- **Examples**: Bubble sort, insertion sort, selection sort

```python
def bubble_sort(array):
    n = len(array)
    for i in range(n):  # O(n)
        for j in range(0, n-i-1):  # O(n)
            if array[j] > array[j+1]:
                array[j], array[j+1] = array[j+1], array[j]
    return array  # O(n²)
```

### 6. **O(2ⁿ) - Exponential Time**
```
Time: ████████████████████████████████████████████████
```
- Doubles with each addition to input
- **Examples**: Recursive Fibonacci (naive), power set generation

```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)  # O(2ⁿ)
```

### 7. **O(n!) - Factorial Time**
```
Time: ████████████████████████████████████████████████████████████
```
- Extremely slow, avoid if possible
- **Examples**: Traveling salesman (brute force), permutation generation

```python
def generate_permutations(array):
    if len(array) <= 1:
        return [array]
    perms = []
    for i in range(len(array)):
        rest = array[:i] + array[i+1:]
        for p in generate_permutations(rest):
            perms.append([array[i]] + p)
    return perms  # O(n!)
```

---

## How to Calculate Big O

### Step-by-Step Process

#### Step 1: Identify Basic Operations
Look for:
- Loops
- Recursive calls
- Function calls
- Comparisons and assignments

#### Step 2: Count Operations
```python
def example(n):
    x = 5           # 1 operation
    y = 10          # 1 operation
    for i in range(n):     # n iterations
        print(i)    # 1 operation per iteration
```
Total: $1 + 1 + n \times 1 = n + 2$

#### Step 3: Keep the Dominant Term
$n + 2 → O(n)$ (drop constants and lower terms)

#### Step 4: Drop Constants
$5n → O(n)$
$n/2 → O(n)$

---

## Rules for Calculating Big O

### Rule 1: Drop Constants
- $O(2n) → O(n)$
- $O(500) → O(1)$
- $O(13n²) → O(n²)$

**Why?** Big O focuses on growth rate, not exact counts.

### Rule 2: Drop Non-Dominant Terms
- $O(n² + n) → O(n²)$
- $O(n + log n) → O(n)$
- $O(n! + 2ⁿ + n²) → O(n!)$

**Why?** The dominant term overwhelms others as $n$ grows.

### Rule 3: Different Inputs = Different Variables
```python
def process_two_arrays(arr1, arr2):
    for item in arr1:  # O(a)
        print(item)
    for item in arr2:  # O(b)
        print(item)
    # Total: O(a + b), NOT O(n)
```

### Rule 4: Sequential Loops Add
```python
def sequential(n):
    for i in range(n):  # O(n)
        pass
    for i in range(n):  # O(n)
        pass
    # Total: O(n) + O(n) = O(2n) = O(n)
```

### Rule 5: Nested Loops Multiply
```python
def nested(n):
    for i in range(n):      # O(n)
        for j in range(n):  # O(n)
            pass
    # Total: O(n) × O(n) = O(n²)
```

### Rule 6: Logarithms for Halving
```python
def halving(n):
    while n > 1:
        n = n // 2  # Halves each iteration
    # Total: O(log n)
```

---

## Space Complexity

Big O also applies to memory usage!

### O(1) - Constant Space
```python
def sum_array(arr):
    total = 0  # Single variable
    for num in arr:
        total += num
    return total  # O(1) space
```

### O(n) - Linear Space
```python
def double_array(arr):
    result = []  # New array of size n
    for num in arr:
        result.append(num * 2)
    return result  # O(n) space
```

### O(n) - Recursive Space
```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)  # O(n) call stack
```

---

## Best, Average, and Worst Case

### Notation Types

- **Big O (O)**: Upper bound (worst case)
- **Big Omega (Ω)**: Lower bound (best case)
- **Big Theta (Θ)**: Tight bound (average case)

### Example: Linear Search

```python
def linear_search(arr, target):
    for i, val in enumerate(arr):
        if val == target:
            return i
    return -1
```

- **Best Case (Ω(1))**: Target is first element
- **Average Case (Θ(n))**: Target is somewhere in middle
- **Worst Case (O(n))**: Target is last element or not present

---

## Examples and Practice

### Example 1: Simple Loop
```python
def print_numbers(n):
    for i in range(n):
        print(i)
```
**Analysis**: One loop from 0 to n
**Answer**: $O(n)$

### Example 2: Nested Loops
```python
def print_pairs(n):
    for i in range(n):
        for j in range(n):
            print(i, j)
```
**Analysis**: Outer loop runs n times, inner loop runs n times for each
**Answer**: $O(n \times n) = O(n²)$

### Example 3: Two Sequential Loops
```python
def two_loops(n):
    for i in range(n):
        print(i)
    for i in range(n):
        print(i)
```
**Analysis**: First loop is O(n), second is O(n), add them
**Answer**: $O(n) + O(n) = O(2n) = O(n)$

### Example 4: Different Input Sizes
```python
def process_arrays(arr1, arr2):
    for i in arr1:
        print(i)
    for i in arr2:
        print(i)
```
**Analysis**: Different arrays, different variables
**Answer**: $O(a + b)$ where a = len(arr1), b = len(arr2)

### Example 5: Logarithmic
```python
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```
**Analysis**: Halves search space each iteration
**Answer**: $O(log n)$

### Example 6: Complex Function
```python
def complex_function(n):
    # Part 1
    for i in range(n):  # O(n)
        print(i)
    
    # Part 2
    for i in range(n):  # O(n)
        for j in range(n):  # O(n)
            print(i, j)  # O(n²) total
    
    # Part 3
    for i in range(100):  # O(1) - constant
        print(i)
```
**Analysis**: 
- Part 1: O(n)
- Part 2: O(n²)
- Part 3: O(1)
- Total: O(n) + O(n²) + O(1)
**Answer**: $O(n²)$ (dominant term)

---

## Complexity Comparison Table

| $n$ | $O(1)$ | $O(log n)$ | $O(n)$ | $O(n log n)$ | $O(n²)$ | $O(2ⁿ)$ | $O(n!)$ |
|-----|--------|------------|--------|--------------|---------|---------|---------|
| 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 |
| 10 | 1 | 3 | 10 | 33 | 100 | 1,024 | 3.6M |
| 100 | 1 | 7 | 100 | 664 | 10,000 | 1.3×10³⁰ | 9.3×10¹⁵⁷ |
| 1,000 | 1 | 10 | 1,000 | 9,966 | 1,000,000 | ∞ | ∞ |
| 10,000 | 1 | 13 | 10,000 | 132,877 | 100,000,000 | ∞ | ∞ |

---

## Quick Reference

### When to Use Each Complexity

- **O(1)**: Direct access (arrays, hash tables)
- **O(log n)**: Binary search, balanced trees
- **O(n)**: Single pass through data
- **O(n log n)**: Efficient sorting
- **O(n²)**: Nested iterations, simple sorts
- **O(2ⁿ)**: Recursive subsets, avoid if possible
- **O(n!)**: Permutations, avoid if possible

### Optimization Strategy

1. **Identify bottlenecks**: Find O(n²) or worse
2. **Use better data structures**: Hash table instead of array search
3. **Apply algorithms**: Binary search instead of linear
4. **Cache results**: Memoization for recursion
5. **Trade space for time**: Store computed values

---

## Practice Problems

Try calculating Big O for these:

1. **Three nested loops**
   ```python
   for i in range(n):
       for j in range(n):
           for k in range(n):
               print(i, j, k)
   ```

2. **Loop with halving**
   ```python
   i = n
   while i > 0:
       print(i)
       i = i // 2
   ```

3. **Mixed operations**
   ```python
   for i in range(n):
       for j in range(i):
           print(i, j)
   ```

### Answers:
1. $O(n³)$
2. $O(log n)$
3. $O(n²)$ (sum of 1+2+3+...+n = n(n+1)/2)

---

## Next Steps

Now that you understand Big O notation, proceed to:
1. [Complexity Visualization Notebook](../notebooks/01_complexity_visualization.ipynb)
2. Practice with real implementations
3. Apply this knowledge to data structure selection

**Remember**: Big O is a tool for making informed decisions about algorithm efficiency!
