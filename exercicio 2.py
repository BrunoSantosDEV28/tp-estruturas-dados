import random

# =====================================================
# 1. BUSCAS
# =====================================================

def linear_search(arr, target):
    comparisons = 0
    for i, value in enumerate(arr):
        comparisons += 1
        if value == target:
            return i, comparisons
    return -1, comparisons


def is_probably_sorted(arr, samples=5):
    n = len(arr)
    if n < 2:
        return True

    for _ in range(samples):
        i = random.randint(0, n - 2)
        if arr[i] > arr[i + 1]:
            return False
    return True


def binary_search(arr, target):
    if not is_probably_sorted(arr):
        return -1, 0, "ERRO: array não ordenado"

    left, right = 0, len(arr) - 1
    comparisons = 0

    while left <= right:
        mid = (left + right) // 2
        comparisons += 1

        if arr[mid] == target:
            return mid, comparisons, "OK"
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1, comparisons, "OK"


# =====================================================
# 2. ORDENAÇÕES
# =====================================================

def bubble_sort(arr):
    arr = arr.copy()
    n = len(arr)
    comparisons = 0
    copies = 0

    for i in range(n):
        for j in range(0, n - i - 1):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                copies += 3

    return arr, comparisons, copies


def selection_sort(arr):
    arr = arr.copy()
    n = len(arr)
    comparisons = 0
    copies = 0

    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            if arr[j] < arr[min_idx]:
                min_idx = j

        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            copies += 3

    return arr, comparisons, copies


def insertion_sort(arr):
    arr = arr.copy()
    comparisons = 0
    copies = 0

    for i in range(1, len(arr)):
        key = arr[i]
        copies += 1
        j = i - 1

        while j >= 0:
            comparisons += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                copies += 1
                j -= 1
            else:
                break

        arr[j + 1] = key
        copies += 1

    return arr, comparisons, copies


# =====================================================
# 3. GERADOR DE DADOS
# =====================================================

def generate_array(n, scenario):
    if scenario == "sorted":
        return list(range(n))
    
    elif scenario == "reversed":
        return list(range(n, 0, -1))
    
    elif scenario == "random":
        arr = list(range(n))
        random.shuffle(arr)
        return arr
    
    elif scenario == "almost_sorted":
        arr = list(range(n))
        for _ in range(max(1, n // 20)):
            i = random.randint(0, n - 1)
            j = random.randint(0, n - 1)
            arr[i], arr[j] = arr[j], arr[i]
        return arr


# =====================================================
# 4. LISTA ENCADEADA
# =====================================================

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            return
        
        current = self.head
        while current.next:
            current = current.next
        
        current.next = new_node


def linked_list_search(ll, target):
    current = ll.head
    index = 0
    comparisons = 0

    while current:
        comparisons += 1
        if current.value == target:
            return index, comparisons
        
        current = current.next
        index += 1

    return -1, comparisons


def array_to_linked_list(arr):
    ll = SinglyLinkedList()
    for value in arr:
        ll.append(value)
    return ll


# =====================================================
# 5. BST
# =====================================================

class BSTNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.comparisons = 0

    def insert(self, value):
        if not self.root:
            self.root = BSTNode(value)
            return

        current = self.root

        while True:
            self.comparisons += 1

            if value < current.value:
                if current.left:
                    current = current.left
                else:
                    current.left = BSTNode(value)
                    return
            else:
                if current.right:
                    current = current.right
                else:
                    current.right = BSTNode(value)
                    return

    def inorder(self):
        result = []

        def traverse(node):
            if node:
                traverse(node.left)
                result.append(node.value)
                traverse(node.right)

        traverse(self.root)
        return result


# =====================================================
# 6. EXPERIMENTOS
# =====================================================

def run_all():
    sizes = [100, 500, 1000]
    scenarios = ["sorted", "reversed", "almost_sorted", "random"]

    for scenario in scenarios:
        print("\n==============================")
        print(f"CENÁRIO: {scenario.upper()}")
        print("==============================")

        for n in sizes:
            arr = generate_array(n, scenario)
            target = arr[-1]

            # BUSCAS
            _, lin_comp = linear_search(arr, target)
            _, bin_comp, status = binary_search(arr, target)

            # ORDENAÇÕES
            _, b_comp, b_copy = bubble_sort(arr)
            _, s_comp, s_copy = selection_sort(arr)
            _, i_comp, i_copy = insertion_sort(arr)

            print(f"\nTamanho: {n}")
            print(f"Linear Search: {lin_comp}")
            print(f"Binary Search: {bin_comp} ({status})")

            print(f"Bubble: comp={b_comp}, copy={b_copy}")
            print(f"Selection: comp={s_comp}, copy={s_copy}")
            print(f"Insertion: comp={i_comp}, copy={i_copy}")

    # =========================
    # COMPARAÇÃO ARRAY vs LISTA
    # =========================
    print("\n==============================")
    print("ARRAY vs LISTA ENCADEADA")
    print("==============================")

    arr = generate_array(1000, "random")
    target = arr[-1]

    ll = array_to_linked_list(arr)

    _, arr_comp = linear_search(arr, target)
    _, ll_comp = linked_list_search(ll, target)

    print(f"Array: {arr_comp}")
    print(f"Lista: {ll_comp}")

    # =========================
    # BST
    # =========================
    print("\n==============================")
    print("BST VALIDAÇÃO")
    print("==============================")

    tree = BST()
    for v in arr:
        tree.insert(v)

    inorder = tree.inorder()

    print(f"Ordenado corretamente? {inorder == sorted(arr)}")
    print(f"Comparações na BST: {tree.comparisons}")


# =====================================================
# EXECUÇÃO
# =====================================================

if __name__ == "__main__":
    run_all()