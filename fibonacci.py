from functools import lru_cache
import timeit
import matplotlib.pyplot as plt


@lru_cache(maxsize=None)
def fibonacci_lru(n: int) -> int:
    if n < 2:
        return n
    return fibonacci_lru(n - 1) + fibonacci_lru(n - 2)


class SplayNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


class SplayTree:
    def __init__(self):
        self.root = None

    def _right_rotate(self, x):
        y = x.left
        x.left = y.right
        y.right = x
        return y

    def _left_rotate(self, x):
        y = x.right
        x.right = y.left
        y.left = x
        return y

    def _splay(self, root, key):
        if root is None or root.key == key:
            return root

        if key < root.key:
            if root.left is None:
                return root
            if key < root.left.key:
                root.left.left = self._splay(root.left.left, key)
                root = self._right_rotate(root)
            elif key > root.left.key:
                root.left.right = self._splay(root.left.right, key)
                if root.left.right:
                    root.left = self._left_rotate(root.left)
            return self._right_rotate(root) if root.left else root
        else:
            if root.right is None:
                return root
            if key > root.right.key:
                root.right.right = self._splay(root.right.right, key)
                root = self._left_rotate(root)
            elif key < root.right.key:
                root.right.left = self._splay(root.right.left, key)
                if root.right.left:
                    root.right = self._right_rotate(root.right)
            return self._left_rotate(root) if root.right else root

    def search(self, key):
        self.root = self._splay(self.root, key)
        if self.root and self.root.key == key:
            return self.root.value
        return None

    def insert(self, key, value):
        if not self.root:
            self.root = SplayNode(key, value)
            return
        self.root = self._splay(self.root, key)
        if self.root.key == key:
            return
        new_node = SplayNode(key, value)
        if key < self.root.key:
            new_node.right = self.root
            new_node.left = self.root.left
            self.root.left = None
        else:
            new_node.left = self.root
            new_node.right = self.root.right
            self.root.right = None
        self.root = new_node


def fibonacci_splay(n: int, tree: SplayTree) -> int:
    cached_value = tree.search(n)
    if cached_value is not None:
        return cached_value
    if n < 2:
        tree.insert(n, n)
        return n
    val = fibonacci_splay(n - 1, tree) + fibonacci_splay(n - 2, tree)
    tree.insert(n, val)
    return val


ns = list(range(0, 951, 50))
lru_times = []
splay_times = []

for n in ns:
    lru_time = timeit.timeit(lambda: fibonacci_lru(n), number=10) / 10
    lru_times.append(lru_time)

    splay_tree = SplayTree()
    splay_time = timeit.timeit(lambda: fibonacci_splay(n, splay_tree), number=10) / 10
    splay_times.append(splay_time)


print(f"{'n':<10}{'LRU Cache Time (s)':<22}{'Splay Tree Time (s)'}")
print("-" * 50)
for n, lru_t, splay_t in zip(ns, lru_times, splay_times):
    print(f"{n:<10}{lru_t:<22.8f}{splay_t:.8f}")


plt.figure(figsize=(10, 6))
plt.plot(ns, lru_times, marker="o", label="LRU Cache")
plt.plot(ns, splay_times, marker="s", label="Splay Tree")
plt.xlabel("n (Fibonacci index)")
plt.ylabel("Average execution time (s)")
plt.title("Fibonacci Calculation Time: LRU Cache vs Splay Tree")
plt.legend()
plt.grid(True)
plt.show()


print("\nВисновки:")
print("1. LRU Cache забезпечує майже миттєвий доступ до вже обчислених значень.")
print("2. Splay Tree значно повільніший через додаткові операції балансування дерева.")
print("3. Для великих n LRU Cache показує стабільно кращий час виконання.")
