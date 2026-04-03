# =====================================================
# EXERCÍCIO 3 - OTIMIZAÇÃO (Big O)
# =====================================================

import random

# ==============================
# 1. DEDUPLICAÇÃO
# ==============================

def deduplicate_slow(arr):
    result = []
    comparisons = 0

    for i in range(len(arr)):
        found = False
        for j in range(len(result)):
            comparisons += 1
            if arr[i] == result[j]:
                found = True
                break
        
        if not found:
            result.append(arr[i])

    return result, comparisons


def deduplicate_fast(arr):
    seen = set()
    result = []
    comparisons = 0

    for item in arr:
        comparisons += 1
        if item not in seen:
            seen.add(item)
            result.append(item)

    return result, comparisons


# ==============================
# 2. TESTE DE EQUIVALÊNCIA
# ==============================

def test_deduplicate():
    arr = [1, 2, 2, 3, 1, 4, 5, 3]

    slow, _ = deduplicate_slow(arr)
    fast, _ = deduplicate_fast(arr)

    print("\nTeste deduplicate:")
    print("Slow:", slow)
    print("Fast:", fast)
    print("São iguais?", slow == fast)


# ==============================
# 3. K SMALLEST (VERSÃO A)
# ==============================

def k_smallest_sort(arr, k):
    arr_sorted = sorted(arr)
    return arr_sorted[:k]


# ==============================
# 4. QUICKSELECT
# ==============================

def partition(arr, low, high, counters):
    pivot = arr[high]
    i = low

    for j in range(low, high):
        counters["comparisons"] += 1
        if arr[j] <= pivot:
            arr[i], arr[j] = arr[j], arr[i]
            counters["swaps"] += 3
            i += 1

    arr[i], arr[high] = arr[high], arr[i]
    counters["swaps"] += 3

    return i


def quickselect(arr, low, high, k, counters):
    if low <= high:
        pivot_index = partition(arr, low, high, counters)

        if pivot_index == k:
            return
        elif pivot_index < k:
            quickselect(arr, pivot_index + 1, high, k, counters)
        else:
            quickselect(arr, low, pivot_index - 1, k, counters)


def k_smallest_quickselect(arr, k):
    arr_copy = arr.copy()
    counters = {"comparisons": 0, "swaps": 0}

    quickselect(arr_copy, 0, len(arr_copy) - 1, k, counters)

    return arr_copy[:k], counters


# ==============================
# 5. BST - K SMALLEST
# ==============================

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, value):
        def _insert(node, value):
            if not node:
                return Node(value)
            if value < node.value:
                node.left = _insert(node.left, value)
            else:
                node.right = _insert(node.right, value)
            return node

        self.root = _insert(self.root, value)


def k_smallest_bst(root, k):
    result = []
    comparisons = 0

    def inorder(node):
        nonlocal comparisons
        if not node or len(result) >= k:
            return
        
        inorder(node.left)
        
        if len(result) < k:
            result.append(node.value)
            comparisons += 1
        
        inorder(node.right)

    inorder(root)
    return result, comparisons


# ==============================
# 6. EXPERIMENTOS
# ==============================

def run_exercicio3():
    print("\n==============================")
    print("EXERCÍCIO 3 - OTIMIZAÇÃO")
    print("==============================")

    sizes = [100, 1000, 5000]

    for n in sizes:
        arr = [random.randint(0, n // 2) for _ in range(n)]

        print(f"\nTamanho: {n}")

        # Deduplicação
        _, slow_comp = deduplicate_slow(arr)
        _, fast_comp = deduplicate_fast(arr)

        print(f"Dedup Slow (O n²): {slow_comp}")
        print(f"Dedup Fast (O n): {fast_comp}")

        # K smallest
        k = n // 10

        _, counters = k_smallest_quickselect(arr, k)

        print(f"K={k}")
        print(f"Sort completo → O(n log n)")
        print(f"QuickSelect → comp: {counters['comparisons']} swaps: {counters['swaps']}")

        # BST
        tree = BST()
        for v in arr:
            tree.insert(v)

        _, bst_comp = k_smallest_bst(tree.root, k)

        print(f"BST (in-order) → comp: {bst_comp}")


# ==============================
# EXECUÇÃO
# ==============================

if __name__ == "__main__":
    print("Iniciando execução do exercício 3...")
    run_exercicio3()
    test_deduplicate()