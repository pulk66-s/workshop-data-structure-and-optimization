#!/usr/bin/env python3
"""
All Data Structure Implementations - Workshop Reference
Run this file to test all implementations
"""

from collections import deque, defaultdict
import heapq
import time


# ============================================================================
# LINEAR DATA STRUCTURES
# ============================================================================

class Stack:
    """LIFO Stack"""
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item)
    
    def pop(self):
        if not self.items:
            raise IndexError("Stack is empty")
        return self.items.pop()
    
    def peek(self):
        if not self.items:
            raise IndexError("Stack is empty")
        return self.items[-1]
    
    def is_empty(self):
        return len(self.items) == 0
    
    def __repr__(self):
        return f"Stack({self.items})"


class Queue:
    """FIFO Queue"""
    def __init__(self):
        self.items = deque()
    
    def enqueue(self, item):
        self.items.append(item)
    
    def dequeue(self):
        if not self.items:
            raise IndexError("Queue is empty")
        return self.items.popleft()
    
    def is_empty(self):
        return len(self.items) == 0
    
    def __repr__(self):
        return f"Queue({list(self.items)})"


class Node:
    """Node for linked list"""
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Singly linked list"""
    def __init__(self):
        self.head = None
        self.size = 0
    
    def append(self, data):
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
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1
    
    def __repr__(self):
        values = []
        current = self.head
        while current:
            values.append(str(current.data))
            current = current.next
        return " -> ".join(values)


# ============================================================================
# TREE DATA STRUCTURES
# ============================================================================

class TreeNode:
    """Node for binary tree"""
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


class BST:
    """Binary Search Tree"""
    def __init__(self):
        self.root = None
    
    def insert(self, val):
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
        return self._search_recursive(self.root, val)
    
    def _search_recursive(self, node, val):
        if not node or node.val == val:
            return node
        if val < node.val:
            return self._search_recursive(node.left, val)
        return self._search_recursive(node.right, val)
    
    def inorder(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node, result):
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.val)
            self._inorder_recursive(node.right, result)


class TrieNode:
    """Node for Trie"""
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    """Trie for string operations"""
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
    
    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end
    
    def starts_with(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True


# ============================================================================
# HASH-BASED STRUCTURES
# ============================================================================

class HashTable:
    """Hash table with chaining"""
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]
    
    def _hash(self, key):
        return hash(key) % self.size
    
    def insert(self, key, value):
        index = self._hash(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index][i] = (key, value)
                return
        self.table[index].append((key, value))
    
    def get(self, key):
        index = self._hash(key)
        for k, v in self.table[index]:
            if k == key:
                return v
        raise KeyError(key)
    
    def delete(self, key):
        index = self._hash(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                del self.table[index][i]
                return
        raise KeyError(key)


# ============================================================================
# GRAPH STRUCTURES
# ============================================================================

class Graph:
    """Graph using adjacency list"""
    def __init__(self, directed=False):
        self.graph = defaultdict(list)
        self.directed = directed
    
    def add_edge(self, u, v, weight=1):
        self.graph[u].append((v, weight))
        if not self.directed:
            self.graph[v].append((u, weight))
    
    def bfs(self, start):
        """Breadth-first search"""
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
        """Depth-first search"""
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
        """Dijkstra's shortest path"""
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


# ============================================================================
# HEAP STRUCTURES
# ============================================================================

class MinHeap:
    """Binary min heap"""
    def __init__(self):
        self.heap = []
    
    def parent(self, i):
        return (i - 1) // 2
    
    def left_child(self, i):
        return 2 * i + 1
    
    def right_child(self, i):
        return 2 * i + 2
    
    def insert(self, val):
        self.heap.append(val)
        self._heapify_up(len(self.heap) - 1)
    
    def _heapify_up(self, i):
        parent = self.parent(i)
        if i > 0 and self.heap[i] < self.heap[parent]:
            self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
            self._heapify_up(parent)
    
    def extract_min(self):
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
        if not self.heap:
            raise IndexError("Heap is empty")
        return self.heap[0]


# ============================================================================
# UNION-FIND
# ============================================================================

class UnionFind:
    """Union-Find with path compression and union by rank"""
    def __init__(self, size):
        self.parent = list(range(size))
        self.rank = [0] * size
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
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
        return self.find(x) == self.find(y)


# ============================================================================
# TESTING FUNCTIONS
# ============================================================================

def test_stack():
    print("\n🧪 Testing Stack...")
    s = Stack()
    s.push(1)
    s.push(2)
    s.push(3)
    assert s.pop() == 3
    assert s.peek() == 2
    print("✅ Stack tests passed!")


def test_queue():
    print("\n🧪 Testing Queue...")
    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    assert q.dequeue() == 1
    assert q.dequeue() == 2
    print("✅ Queue tests passed!")


def test_linked_list():
    print("\n🧪 Testing Linked List...")
    ll = LinkedList()
    ll.append(1)
    ll.append(2)
    ll.prepend(0)
    assert ll.head.data == 0
    assert ll.size == 3
    print(f"  List: {ll}")
    print("✅ Linked List tests passed!")


def test_bst():
    print("\n🧪 Testing Binary Search Tree...")
    bst = BST()
    for val in [5, 3, 7, 1, 9]:
        bst.insert(val)
    assert bst.search(7) is not None
    assert bst.search(10) is None
    assert bst.inorder() == [1, 3, 5, 7, 9]
    print(f"  Inorder: {bst.inorder()}")
    print("✅ BST tests passed!")


def test_trie():
    print("\n🧪 Testing Trie...")
    trie = Trie()
    words = ["apple", "app", "application"]
    for word in words:
        trie.insert(word)
    assert trie.search("app") == True
    assert trie.search("appl") == False
    assert trie.starts_with("app") == True
    print("✅ Trie tests passed!")


def test_hash_table():
    print("\n🧪 Testing Hash Table...")
    ht = HashTable()
    ht.insert("name", "Alice")
    ht.insert("age", 25)
    assert ht.get("name") == "Alice"
    assert ht.get("age") == 25
    print("✅ Hash Table tests passed!")


def test_graph():
    print("\n🧪 Testing Graph...")
    g = Graph()
    g.add_edge('A', 'B')
    g.add_edge('B', 'C')
    g.add_edge('A', 'C')
    bfs_result = g.bfs('A')
    dfs_result = g.dfs('A')
    assert 'B' in bfs_result and 'C' in bfs_result
    assert 'B' in dfs_result and 'C' in dfs_result
    print(f"  BFS from A: {bfs_result}")
    print(f"  DFS from A: {dfs_result}")
    print("✅ Graph tests passed!")


def test_min_heap():
    print("\n🧪 Testing Min Heap...")
    heap = MinHeap()
    for val in [5, 3, 7, 1, 9]:
        heap.insert(val)
    assert heap.extract_min() == 1
    assert heap.extract_min() == 3
    assert heap.peek() == 5
    print("✅ Min Heap tests passed!")


def test_union_find():
    print("\n🧪 Testing Union-Find...")
    uf = UnionFind(10)
    uf.union(0, 1)
    uf.union(1, 2)
    assert uf.connected(0, 2) == True
    assert uf.connected(0, 3) == False
    print("✅ Union-Find tests passed!")


def run_all_tests():
    print("=" * 60)
    print("🚀 Data Structures Workshop - Running All Tests")
    print("=" * 60)
    
    test_stack()
    test_queue()
    test_linked_list()
    test_bst()
    test_trie()
    test_hash_table()
    test_graph()
    test_min_heap()
    test_union_find()
    
    print("\n" + "=" * 60)
    print("✅ ALL TESTS PASSED!")
    print("=" * 60)


# ============================================================================
# COMPLEXITY ANALYSIS EXAMPLES
# ============================================================================

def demonstrate_complexity():
    print("\n" + "=" * 60)
    print("📊 Complexity Analysis Demo")
    print("=" * 60)
    
    sizes = [100, 1000, 10000]
    
    print("\n1. O(1) - Array Access")
    for n in sizes:
        arr = list(range(n))
        start = time.time()
        _ = arr[n // 2]  # Access middle element
        elapsed = time.time() - start
        print(f"  n={n:>5}: {elapsed*1e6:.2f} μs")
    
    print("\n2. O(log n) - Binary Search")
    for n in sizes:
        arr = list(range(n))
        target = n // 2
        start = time.time()
        # Binary search
        left, right = 0, len(arr) - 1
        while left <= right:
            mid = (left + right) // 2
            if arr[mid] == target:
                break
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        elapsed = time.time() - start
        print(f"  n={n:>5}: {elapsed*1e6:.2f} μs")
    
    print("\n3. O(n) - Linear Search")
    for n in sizes:
        arr = list(range(n))
        target = n - 1  # Last element
        start = time.time()
        for val in arr:
            if val == target:
                break
        elapsed = time.time() - start
        print(f"  n={n:>5}: {elapsed*1e6:.2f} μs")


# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    run_all_tests()
    demonstrate_complexity()
    
    print("\n" + "=" * 60)
    print("📚 Workshop Complete!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Review QUICK_REFERENCE.md for data structure overview")
    print("2. Check COMPLEXITY_CHEAT_SHEET.md for Big O reference")
    print("3. Follow LEARNING_PLAN.md for structured learning")
    print("4. Explore Jupyter notebooks in notebooks/ directory")
    print("\n🚀 Happy coding!")
