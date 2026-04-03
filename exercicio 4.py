# =====================================================
# EXERCÍCIO 4 - HASHTABLE COM ENCADEAMENTO
# =====================================================

# ==============================
# NÓ DA LISTA (BUCKET)
# ==============================
class HashNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


# ==============================
# HASHTABLE
# ==============================
class HashTableChained:
    def __init__(self, capacity=8):
        self.capacity = capacity
        self.size = 0
        self.buckets = [None] * capacity
        self.comparisons = 0  # instrumentação

    def _hash(self, key):
        return hash(key) % self.capacity

    def __len__(self):
        return self.size

    def load_factor(self):
        return self.size / self.capacity

    # ==========================
    # PUT
    # ==========================
    def put(self, key, value):
        index = self._hash(key)
        current = self.buckets[index]

        while current:
            self.comparisons += 1
            if current.key == key:
                current.value = value  # update
                return
            current = current.next

        new_node = HashNode(key, value)
        new_node.next = self.buckets[index]
        self.buckets[index] = new_node
        self.size += 1

        if self.load_factor() > 0.75:
            self._resize()

    # ==========================
    # GET
    # ==========================
    def get(self, key):
        index = self._hash(key)
        current = self.buckets[index]

        while current:
            self.comparisons += 1
            if current.key == key:
                return current.value
            current = current.next

        return None

    # ==========================
    # DELETE
    # ==========================
    def delete(self, key):
        index = self._hash(key)
        current = self.buckets[index]
        prev = None

        while current:
            self.comparisons += 1
            if current.key == key:
                if prev:
                    prev.next = current.next
                else:
                    self.buckets[index] = current.next
                self.size -= 1
                return True

            prev = current
            current = current.next

        return False

    # ==========================
    # RESIZE (REHASH)
    # ==========================
    def _resize(self):
        old_buckets = self.buckets
        old_capacity = self.capacity

        self.capacity *= 2
        self.buckets = [None] * self.capacity
        self.size = 0

        # reset comparações pra não poluir métrica
        old_comparisons = self.comparisons
        self.comparisons = 0

        for head in old_buckets:
            current = head
            while current:
                self.put(current.key, current.value)
                current = current.next

        print(f"Rehash realizado: {old_capacity} → {self.capacity}")

        # mantém histórico (opcional)
        self.comparisons += old_comparisons


# ==============================
# TESTES DE REHASH
# ==============================
def test_rehash():
    print("\n==============================")
    print("TESTE REHASH")
    print("==============================")

    ht = HashTableChained(capacity=4)

    for i in range(20):
        ht.put(i, i * 10)

    ok = True
    for i in range(20):
        if ht.get(i) != i * 10:
            ok = False
            break

    print("Rehash manteve dados?", ok)
    print("Tamanho:", len(ht))
    print("Capacidade:", ht.capacity)


# ==============================
# TESTE DE COLISÃO (ADVERSARIAL)
# ==============================
class BadHash:
    def __init__(self, value):
        self.value = value

    def __hash__(self):
        return 1  # força colisão

    def __eq__(self, other):
        return isinstance(other, BadHash) and self.value == other.value


def test_collisions():
    print("\n==============================")
    print("TESTE COLISÕES")
    print("==============================")

    ht = HashTableChained(capacity=4)

    keys = [BadHash(i) for i in range(10)]

    for k in keys:
        ht.put(k, k.value)

    for k in keys:
        ht.get(k)

    print("Comparações com colisão:", ht.comparisons)
    print("Tamanho:", len(ht))
    print("Load factor:", ht.load_factor())


# ==============================
# EXPERIMENTO DE DESEMPENHO
# ==============================
def run_exercicio4():
    print("\n==============================")
    print("EXERCÍCIO 4 - HASHTABLE")
    print("==============================")

    ht = HashTableChained()

    # inserção
    for i in range(1000):
        ht.put(i, i)

    print("\n--- Inserção ---")
    print("Load factor:", round(ht.load_factor(), 2))
    print("Comparações:", ht.comparisons)

    # acesso
    before = ht.comparisons

    for i in range(1000):
        ht.get(i)

    after = ht.comparisons

    print("\n--- Busca ---")
    print("Comparações nesta fase:", after - before)

    # testes
    test_rehash()
    test_collisions()


# ==============================
# EXECUÇÃO
# ==============================
if __name__ == "__main__":
    print("Iniciando exercício 4...")
    run_exercicio4()