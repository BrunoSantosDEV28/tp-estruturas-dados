import random

# ==============================
# 1. BUSCA LINEAR
# ==============================
def linear_search(arr, target):
    comparisons = 0
    
    for i, value in enumerate(arr):
        comparisons += 1
        if value == target:
            return i, comparisons
    
    return -1, comparisons


# ==============================
# 2. VERIFICAÇÃO (FALHA RÁPIDA)
# ==============================
def is_probably_sorted(arr, samples=5):
    n = len(arr)
    
    if n < 2:
        return True

    for _ in range(samples):
        i = random.randint(0, n - 2)
        if arr[i] > arr[i + 1]:
            return False
    
    return True


# ==============================
# 3. BUSCA BINÁRIA
# ==============================
def binary_search(arr, target):
    if not is_probably_sorted(arr):
        return -1, 0, "ERRO: array não ordenado"

    left = 0
    right = len(arr) - 1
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


# ==============================
# 4. GERADOR DE ARRAYS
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


# ==============================
# 5. LISTA ENCADEADA
# ==============================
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


# ==============================
# 6. BUSCA NA LISTA
# ==============================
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


# ==============================
# 7. CONVERSÃO ARRAY → LISTA
# ==============================
def array_to_linked_list(arr):
    ll = SinglyLinkedList()
    for value in arr:
        ll.append(value)
    return ll


# ==============================
# 8. EXPERIMENTOS
# ==============================
def run_experiments():
    sizes = [10**2, 10**3, 10**4, 10**5]  # (10^6 pode ser pesado)
    scenarios = ["sorted", "reversed", "random"]

    for n in sizes:
        print(f"\n==============================")
        print(f"TAMANHO: {n}")
        print(f"==============================")

        for scenario in scenarios:
            arr = generate_array(n, scenario)
            target = arr[-1]

            # Busca linear
            _, lin_comp = linear_search(arr, target)

            # Busca binária
            _, bin_comp, status = binary_search(arr, target)

            print(f"\nCENÁRIO: {scenario.upper()}")
            print(f"Linear: {lin_comp} comparações")
            print(f"Binária: {bin_comp} comparações ({status})")


# ==============================
# 9. COMPARAÇÃO ARRAY vs LISTA
# ==============================
def compare_structures():
    print("\n==============================")
    print("COMPARAÇÃO ARRAY vs LISTA")
    print("==============================")

    arr = generate_array(10**4, "random")
    target = arr[-1]

    ll = array_to_linked_list(arr)

    # Array
    _, arr_comp = linear_search(arr, target)

    # Lista
    _, ll_comp = linked_list_search(ll, target)

    print(f"Array: {arr_comp} comparações")
    print(f"Lista encadeada: {ll_comp} comparações")


# ==============================
# EXECUÇÃO
# ==============================
if __name__ == "__main__":
    run_experiments()
    compare_structures()