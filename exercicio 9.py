# =====================================================
# EXERCÍCIO 9 - QUICKSORT E QUICKSELECT
# =====================================================

import random

# ==============================
# INSERTION SORT (subarray)
# ==============================
def insertion_sort_partial(arr, left, right, counters):
    for i in range(left + 1, right + 1):
        key = arr[i]
        counters["copies"] += 1
        j = i - 1

        while j >= left:
            counters["comparisons"] += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                counters["copies"] += 1
                j -= 1
            else:
                break

        arr[j + 1] = key
        counters["copies"] += 1


# ==============================
# PARTITION
# ==============================
def partition(arr, low, high, counters):
    pivot = arr[high]
    i = low

    for j in range(low, high):
        counters["comparisons"] += 1
        if arr[j] <= pivot:
            arr[i], arr[j] = arr[j], arr[i]
            counters["copies"] += 3
            i += 1

    arr[i], arr[high] = arr[high], arr[i]
    counters["copies"] += 3

    return i


# ==============================
# QUICKSORT
# ==============================
def quicksort(arr, short=10):
    arr = arr.copy()
    counters = {"comparisons": 0, "copies": 0}

    def _quicksort(low, high):
        if low >= high:
            return

        if high - low + 1 <= short:
            insertion_sort_partial(arr, low, high, counters)
            return

        pi = partition(arr, low, high, counters)
        _quicksort(low, pi - 1)
        _quicksort(pi + 1, high)

    _quicksort(0, len(arr) - 1)
    return arr, counters


# ==============================
# QUICKSELECT
# ==============================
def quickselect(arr, k):
    if k < 0 or k >= len(arr):
        raise ValueError("k fora do intervalo")

    arr = arr.copy()
    counters = {"comparisons": 0, "copies": 0}

    def _quickselect(low, high):
        if low <= high:
            pi = partition(arr, low, high, counters)

            if pi == k:
                return arr[pi]
            elif pi < k:
                return _quickselect(pi + 1, high)
            else:
                return _quickselect(low, pi - 1)

        return None  # segurança

    result = _quickselect(0, len(arr) - 1)
    return result, counters


# ==============================
# LISTA ENCADEADA
# ==============================
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        new = Node(value)
        if not self.head:
            self.head = new
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.value)
            current = current.next
        return result


# ==============================
# PARTIÇÃO EM LISTA
# ==============================
def partition_linked_list(ll, pivot):
    less = SinglyLinkedList()
    equal = SinglyLinkedList()
    greater = SinglyLinkedList()

    current = ll.head

    while current:
        if current.value < pivot:
            less.append(current.value)
        elif current.value == pivot:
            equal.append(current.value)
        else:
            greater.append(current.value)

        current = current.next

    return less, equal, greater


# ==============================
# GERADOR
# ==============================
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
        for _ in range(n // 10):
            i = random.randint(0, n - 1)
            j = random.randint(0, n - 1)
            arr[i], arr[j] = arr[j], arr[i]
        return arr


# ==============================
# EXECUÇÃO
# ==============================
def run_exercicio9():
    print("\n==============================")
    print("EXERCÍCIO 9 - QUICKSORT")
    print("==============================")

    sizes = [100, 1000]
    scenarios = ["sorted", "reversed", "random", "almost_sorted"]
    shorts = [5, 10, 20]

    for scenario in scenarios:
        print(f"\n--- {scenario.upper()} ---")

        for n in sizes:
            arr = generate_array(n, scenario)

            for s in shorts:
                _, counters = quicksort(arr, short=s)
                print(f"n={n}, short={s} → comp={counters['comparisons']} copy={counters['copies']}")

    # QUICKSELECT
    print("\n--- QUICKSELECT ---")

    arr = generate_array(1000, "random")
    k = len(arr) // 2

    val, counters = quickselect(arr, k)

    print(f"k={k}, valor={val}")
    print(f"Comparações: {counters['comparisons']}")

    # LISTA ENCADEADA
    print("\n--- PARTIÇÃO EM LISTA ENCADEADA ---")

    ll = SinglyLinkedList()
    for v in [5, 2, 8, 5, 1, 9]:
        ll.append(v)

    less, equal, greater = partition_linked_list(ll, 5)

    print("Menores:", less.to_list())
    print("Iguais:", equal.to_list())
    print("Maiores:", greater.to_list())


# ==============================
# MAIN
# ==============================
if __name__ == "__main__":
    print("Iniciando exercício 9...")
    run_exercicio9()