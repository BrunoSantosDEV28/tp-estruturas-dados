# =====================================================
# EXERCÍCIO 11 - DOUBLY LINKED LIST + DEQUE
# =====================================================

# ==============================
# EXCEÇÕES
# ==============================
class EmptyDeque(Exception):
    pass


# ==============================
# NÓ DUPLO
# ==============================
class DNode:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


# ==============================
# LISTA DUPLAMENTE ENCADEADA
# ==============================
class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def insert_first(self, value):
        node = DNode(value)

        if self.is_empty():
            self.head = self.tail = node
        else:
            node.next = self.head
            self.head.prev = node
            self.head = node

        self.size += 1

    def insert_last(self, value):
        node = DNode(value)

        if self.is_empty():
            self.head = self.tail = node
        else:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node

        self.size += 1

    def delete_first(self):
        if self.is_empty():
            raise EmptyDeque("Lista vazia")

        value = self.head.value

        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None

        self.size -= 1
        return value

    def delete_last(self):
        if self.is_empty():
            raise EmptyDeque("Lista vazia")

        value = self.tail.value

        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None

        self.size -= 1
        return value

    def __str__(self):
        values = []
        current = self.head
        while current:
            values.append(str(current.value))
            current = current.next
        return " <-> ".join(values)


# ==============================
# DEQUE
# ==============================
class Deque:
    def __init__(self):
        self.dll = DoublyLinkedList()

    def insert_left(self, value):
        self.dll.insert_first(value)

    def insert_right(self, value):
        self.dll.insert_last(value)

    def remove_left(self):
        return self.dll.delete_first()

    def remove_right(self):
        return self.dll.delete_last()

    def peek_left(self):
        if self.dll.is_empty():
            raise EmptyDeque("Deque vazio")
        return self.dll.head.value

    def peek_right(self):
        if self.dll.is_empty():
            raise EmptyDeque("Deque vazio")
        return self.dll.tail.value

    def is_empty(self):
        return self.dll.is_empty()

    def __str__(self):
        return str(self.dll)


# ==============================
# VERIFICAÇÃO DE INVARIANTES
# ==============================
def check_invariants(dll):
    count = 0
    current = dll.head
    prev = None

    while current:
        if current.prev != prev:
            raise Exception("Erro de ponteiro prev")
        prev = current
        current = current.next
        count += 1

    if count != dll.size:
        raise Exception("Erro de tamanho inconsistente")

    count_back = 0
    current = dll.tail
    next_node = None

    while current:
        if current.next != next_node:
            raise Exception("Erro de ponteiro next")
        next_node = current
        current = current.prev
        count_back += 1

    if count_back != dll.size:
        raise Exception("Erro de tamanho reverso")


# ==============================
# TESTES
# ==============================
def run_exercicio11():
    print("\n==============================")
    print("EXERCÍCIO 11 - DEQUE")
    print("==============================")

    dq = Deque()

    print("\n--- Operações ---")
    try:
        dq.insert_left(1)
        dq.insert_right(2)
        dq.insert_left(0)
        dq.insert_right(3)

        print("Deque:", dq)
        print("Peek left:", dq.peek_left())
        print("Peek right:", dq.peek_right())

        print("Remove left:", dq.remove_left())
        print("Remove right:", dq.remove_right())

        print("Deque após remoções:", dq)

        dq.insert_right(10)
        dq.insert_left(-1)

        print("Deque final:", dq)

        print("Remove left:", dq.remove_left())
        print("Remove right:", dq.remove_right())

    except Exception as e:
        print("Erro:", e)

    # ==========================
    # TESTE DE INVARIANTES
    # ==========================
    print("\n--- Teste de invariantes ---")

    dll = DoublyLinkedList()

    for i in range(100):
        dll.insert_last(i)

    for i in range(50):
        dll.delete_first()
        dll.delete_last()

    try:
        check_invariants(dll)
        print("Invariantes OK")
    except Exception as e:
        print("Erro estrutural:", e)


# ==============================
# MAIN
# ==============================
if __name__ == "__main__":
    print("Iniciando exercício 11...")
    run_exercicio11()