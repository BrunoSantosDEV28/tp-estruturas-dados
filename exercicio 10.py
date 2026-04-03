# =====================================================
# EXERCÍCIO 10 - LISTA ENCADEADA
# =====================================================

# ==============================
# NÓ
# ==============================
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


# ==============================
# LISTA ENCADEADA
# ==============================
class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None  # decisão de design
        self.size = 0

    def insert_first(self, value):
        new = Node(value)
        new.next = self.head
        self.head = new

        if self.tail is None:
            self.tail = new

        self.size += 1

    def insert_last(self, value):
        new = Node(value)

        if not self.head:
            self.head = self.tail = new
        else:
            self.tail.next = new
            self.tail = new

        self.size += 1

    def search(self, value):
        current = self.head
        steps = 0

        while current:
            steps += 1
            if current.value == value:
                return current, steps
            current = current.next

        return None, steps

    def delete(self, value):
        current = self.head
        prev = None

        while current:
            if current.value == value:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next

                if current == self.tail:
                    self.tail = prev

                self.size -= 1
                return True

            prev = current
            current = current.next

        return False

    def insert_at(self, index, value):
        if index < 0 or index > self.size:
            raise IndexError("Índice inválido")

        if index == 0:
            self.insert_first(value)
            return

        if index == self.size:
            self.insert_last(value)
            return

        current = self.head
        for _ in range(index - 1):
            current = current.next

        new = Node(value)
        new.next = current.next
        current.next = new

        self.size += 1

    def delete_at(self, index):
        if index < 0 or index >= self.size:
            raise IndexError("Índice inválido")

        if index == 0:
            removed = self.head
            self.head = self.head.next

            if self.size == 1:
                self.tail = None

            self.size -= 1
            return removed.value

        current = self.head
        for _ in range(index - 1):
            current = current.next

        removed = current.next

        if removed == self.tail:
            self.tail = current

        current.next = removed.next
        self.size -= 1

        return removed.value

    def __len__(self):
        return self.size

    def __str__(self):
        values = []
        current = self.head
        while current:
            values.append(str(current.value))
            current = current.next
        return " -> ".join(values)


# ==============================
# EXPERIMENTO DE BUSCA
# ==============================
def experiment_search():
    print("\n--- Experimento de busca (O(n)) ---")

    sizes = [1000, 5000, 10000]

    for n in sizes:
        ll = SinglyLinkedList()

        for i in range(n):
            ll.insert_last(i)

        _, steps = ll.search(n - 1)

        print(f"n={n} → passos={steps}")


# ==============================
# TESTES
# ==============================
def run_exercicio10():
    print("\n==============================")
    print("EXERCÍCIO 10 - LINKED LIST")
    print("==============================")

    ll = SinglyLinkedList()

    print("\n--- Inserções ---")
    ll.insert_first(1)
    ll.insert_last(2)
    ll.insert_last(3)
    ll.insert_at(1, 10)
    print("Lista:", ll)

    print("\n--- Busca ---")
    node, steps = ll.search(3)
    print("Busca 3:", "Encontrado" if node else "Não", "| passos:", steps)

    print("\n--- Delete por valor ---")
    ll.delete(10)
    print("Após delete 10:", ll)

    print("\n--- Delete por posição ---")
    removed = ll.delete_at(1)
    print("Removido:", removed)
    print("Lista:", ll)

    print("\nTamanho:", len(ll))

    # Experimento
    experiment_search()


# ==============================
# MAIN
# ==============================
if __name__ == "__main__":
    print("Iniciando exercício 10...")
    run_exercicio10()