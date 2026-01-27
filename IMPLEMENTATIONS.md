# Implementation Examples: Common Data Structures in Python

This file contains clean, production-ready implementations of all major data structures.

## Table of Contents
1. [Linear Structures](#linear-structures)
2. [Trees](#trees)
3. [Graphs](#graphs)
4. [Hash Structures](#hash-structures)
5. [Heaps](#heaps)

---

## Linear Structures

### Stack
```python
class Stack:
    """LIFO Stack - O(1) for all operations"""
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item)
    
    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.items.pop()
    
    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.items[-1]
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)
```

### Queue
```python
from collections import deque

class Queue:
    """FIFO Queue - O(1) for all operations"""
    def __init__(self):
        self.items = deque()
    
    def enqueue(self, item):
        self.items.append(item)
    
    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.items.popleft()
    
    def peek(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.items[0]
    
    def is_empty(self):
        return len(self.items) == 0
```

### Linked List
```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    """Singly Linked List"""
    def __init__(self):
        self.head = None
        self.size = 0
    
    def append(self, data):
        """Add to end - O(n)"""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self.size += 1
    
    def prepend(self, data):
        """Add to beginning - O(1)"""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1
    
    def delete(self, key):
        """Delete first occurrence - O(n)"""
        current = self.head
        if current and current.data == key:
            self.head = current.next
            self.size -= 1
            return
        
        prev = None
        while current and current.data != key:
            prev = current
            current = current.next
        
        if current:
            prev.next = current.next
            self.size -= 1
```

---

## Trees

### Binary Search Tree
```python
class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

class BST:
    """Binary Search Tree"""
    def __init__(self):
        self.root = None
    
    def insert(self, val):
        """Insert value - O(log n) average, O(n) worst"""
        if not self.root:
            self.root = TreeNode(val)
        else:
            self._insert_recursive(self.root, val)
    
    def _insert_recursive(self, node, val):
        if val < node.val:
            if node.left:
                self._insert_recursive(node.left, val)
            else:
                node.left = TreeNode(val)
        else:
            if node.right:
                self._insert_recursive(node.right, val)
            else:
                node.right = TreeNode(val)
    
    def search(self, val):
        """Search for value - O(log n) average"""
        return self._search_recursive(self.root, val)
    
    def _search_recursive(self, node, val):
        if not node or node.val == val:
            return node
        if val < node.val:
            return self._search_recursive(node.left, val)
        return self._search_recursive(node.right, val)
    
    def inorder(self):
        """Inorder traversal - O(n)"""
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node, result):
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.val)
            self._inorder_recursive(node.right, result)
```

### Trie (Prefix Tree)
```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    """Trie for string storage and prefix searches"""
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):
        """Insert word - O(k) where k = len(word)"""
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
    
    def search(self, word):
        """Search for exact word - O(k)"""
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end
    
    def starts_with(self, prefix):
        """Check if any word starts with prefix - O(k)"""
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True
```

---

## Graphs

### Graph (Adjacency List)
```python
from collections import defaultdict, deque

class Graph:
    """Graph using adjacency list representation"""
    def __init__(self, directed=False):
        self.graph = defaultdict(list)
        self.directed = directed
    
    def add_edge(self, u, v, weight=1):
        """Add edge - O(1)"""
        self.graph[u].append((v, weight))
        if not self.directed:
            self.graph[v].append((u, weight))
    
    def bfs(self, start):
        """Breadth-First Search - O(V + E)"""
        visited = set()
        queue = deque([start])
        result = []
        
        while queue:
            vertex = queue.popleft()
            if vertex not in visited:
                visited.add(vertex)
                result.append(vertex)
                for neighbor, _ in self.graph[vertex]:
                    if neighbor not in visited:
                        queue.append(neighbor)
        return result
    
    def dfs(self, start):
        """Depth-First Search - O(V + E)"""
        visited = set()
        result = []
        self._dfs_recursive(start, visited, result)
        return result
    
    def _dfs_recursive(self, vertex, visited, result):
        visited.add(vertex)
        result.append(vertex)
        for neighbor, _ in self.graph[vertex]:
            if neighbor not in visited:
                self._dfs_recursive(neighbor, visited, result)
    
    def dijkstra(self, start):
        """Dijkstra's shortest path - O((V + E) log V)"""
        import heapq
        distances = {vertex: float('infinity') for vertex in self.graph}
        distances[start] = 0
        pq = [(0, start)]
        
        while pq:
            current_dist, current = heapq.heappop(pq)
            
            if current_dist > distances[current]:
                continue
            
            for neighbor, weight in self.graph[current]:
                distance = current_dist + weight
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    heapq.heappush(pq, (distance, neighbor))
        
        return distances
```

---

## Hash Structures

### Hash Table (with chaining)
```python
class HashTable:
    """Hash table with separate chaining"""
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]
    
    def _hash(self, key):
        """Hash function"""
        return hash(key) % self.size
    
    def insert(self, key, value):
        """Insert key-value pair - O(1) average"""
        index = self._hash(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index][i] = (key, value)
                return
        self.table[index].append((key, value))
    
    def get(self, key):
        """Get value by key - O(1) average"""
        index = self._hash(key)
        for k, v in self.table[index]:
            if k == key:
                return v
        raise KeyError(key)
    
    def delete(self, key):
        """Delete key - O(1) average"""
        index = self._hash(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                del self.table[index][i]
                return
        raise KeyError(key)
```

---

## Heaps

### Min Heap
```python
class MinHeap:
    """Binary Min Heap"""
    def __init__(self):
        self.heap = []
    
    def parent(self, i):
        return (i - 1) // 2
    
    def left_child(self, i):
        return 2 * i + 1
    
    def right_child(self, i):
        return 2 * i + 2
    
    def insert(self, val):
        """Insert value - O(log n)"""
        self.heap.append(val)
        self._heapify_up(len(self.heap) - 1)
    
    def _heapify_up(self, i):
        parent = self.parent(i)
        if i > 0 and self.heap[i] < self.heap[parent]:
            self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
            self._heapify_up(parent)
    
    def extract_min(self):
        """Remove and return minimum - O(log n)"""
        if not self.heap:
            raise IndexError("Heap is empty")
        
        if len(self.heap) == 1:
            return self.heap.pop()
        
        min_val = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._heapify_down(0)
        return min_val
    
    def _heapify_down(self, i):
        min_index = i
        left = self.left_child(i)
        right = self.right_child(i)
        
        if left < len(self.heap) and self.heap[left] < self.heap[min_index]:
            min_index = left
        if right < len(self.heap) and self.heap[right] < self.heap[min_index]:
            min_index = right
        
        if min_index != i:
            self.heap[i], self.heap[min_index] = self.heap[min_index], self.heap[i]
            self._heapify_down(min_index)
    
    def peek(self):
        """Get minimum without removing - O(1)"""
        if not self.heap:
            raise IndexError("Heap is empty")
        return self.heap[0]
```

### Priority Queue
```python
import heapq

class PriorityQueue:
    """Priority Queue using heapq"""
    def __init__(self):
        self.heap = []
        self.counter = 0
    
    def push(self, item, priority):
        """Add item with priority - O(log n)"""
        heapq.heappush(self.heap, (priority, self.counter, item))
        self.counter += 1
    
    def pop(self):
        """Remove and return highest priority item - O(log n)"""
        if not self.heap:
            raise IndexError("Queue is empty")
        return heapq.heappop(self.heap)[2]
    
    def is_empty(self):
        return len(self.heap) == 0
```

---

## Union-Find (Disjoint Set)

```python
class UnionFind:
    """Union-Find with path compression and union by rank"""
    def __init__(self, size):
        self.parent = list(range(size))
        self.rank = [0] * size
    
    def find(self, x):
        """Find root with path compression - O(α(n)) ≈ O(1)"""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        """Union by rank - O(α(n)) ≈ O(1)"""
        root_x = self.find(x)
        root_y = self.find(y)
        
        if root_x == root_y:
            return False
        
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1
        
        return True
    
    def connected(self, x, y):
        """Check if x and y are in same set - O(α(n))"""
        return self.find(x) == self.find(y)
```

---

## Usage Examples

### Stack Application: Balanced Parentheses
```python
def is_balanced(s):
    stack = Stack()
    pairs = {'(': ')', '[': ']', '{': '}'}
    
    for char in s:
        if char in pairs:
            stack.push(char)
        elif char in pairs.values():
            if stack.is_empty() or pairs[stack.pop()] != char:
                return False
    return stack.is_empty()
```

### BFS Application: Shortest Path
```python
def shortest_path_bfs(graph, start, end):
    queue = deque([(start, [start])])
    visited = {start}
    
    while queue:
        vertex, path = queue.popleft()
        if vertex == end:
            return path
        
        for neighbor, _ in graph.graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    
    return None
```

### Trie Application: Autocomplete
```python
def autocomplete(trie, prefix):
    """Find all words with given prefix"""
    node = trie.root
    for char in prefix:
        if char not in node.children:
            return []
        node = node.children[char]
    
    words = []
    def dfs(node, current):
        if node.is_end:
            words.append(prefix + current)
        for char, child in node.children.items():
            dfs(child, current + char)
    
    dfs(node, "")
    return words
```

---

## Testing Your Implementations

```python
def test_stack():
    s = Stack()
    s.push(1)
    s.push(2)
    s.push(3)
    assert s.pop() == 3
    assert s.peek() == 2
    assert s.size() == 2

def test_bst():
    bst = BST()
    for val in [5, 3, 7, 1, 9]:
        bst.insert(val)
    assert bst.search(7) is not None
    assert bst.search(10) is None
    assert bst.inorder() == [1, 3, 5, 7, 9]

def test_graph():
    g = Graph()
    g.add_edge('A', 'B')
    g.add_edge('B', 'C')
    g.add_edge('A', 'C')
    assert 'B' in g.bfs('A')
    assert 'C' in g.dfs('A')

if __name__ == "__main__":
    test_stack()
    test_bst()
    test_graph()
    print("✅ All tests passed!")
```

---

## Performance Tips

1. **Use built-in structures when possible**:
   - `list` for stack
   - `collections.deque` for queue
   - `heapq` for heap
   - `dict` for hash table

2. **Profile before optimizing**:
   ```python
   import time
   start = time.time()
   # your code
   print(f"Time: {time.time() - start:.4f}s")
   ```

3. **Memory matters**: Track space complexity too

4. **Test edge cases**: Empty, single element, duplicates

---

**Happy Coding! 🚀**
