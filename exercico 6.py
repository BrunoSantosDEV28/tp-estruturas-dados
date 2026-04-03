# =====================================================
# EXERCÍCIO 6 - SIMULADOR DE EVENTOS
# =====================================================

# ==============================
# QUEUE (DO EXERCÍCIO 5)
# ==============================
class QueueOverflow(Exception):
    pass

class QueueUnderflow(Exception):
    pass


class Queue:
    def __init__(self, capacity):
        self.data = [None] * capacity
        self.capacity = capacity
        self.front = 0
        self.rear = 0
        self.size = 0

    def enqueue(self, value):
        if self.size == self.capacity:
            raise QueueOverflow("Fila cheia")

        self.data[self.rear] = value
        self.rear = (self.rear + 1) % self.capacity
        self.size += 1

    def dequeue(self):
        if self.size == 0:
            raise QueueUnderflow("Fila vazia")

        value = self.data[self.front]
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return value


# ==============================
# CLIENTE
# ==============================
class Client:
    def __init__(self, queue_name, id_num, arrival_time):
        self.queue_name = queue_name
        self.id_num = id_num
        self.id = f"{queue_name}{id_num}"
        self.arrival_time = arrival_time


# ==============================
# BST PARA INDEXAÇÃO
# ==============================
class EventNode:
    def __init__(self, key, data):
        self.key = key
        self.data = data
        self.left = None
        self.right = None


class EventBST:
    def __init__(self):
        self.root = None

    def insert(self, key, data):
        def _insert(node, key, data):
            if not node:
                return EventNode(key, data)

            if key < node.key:
                node.left = _insert(node.left, key, data)
            else:
                node.right = _insert(node.right, key, data)

            return node

        self.root = _insert(self.root, key, data)

    def search(self, key):
        node = self.root
        while node:
            if key == node.key:
                return node.data
            elif key < node.key:
                node = node.left
            else:
                node = node.right
        return None

    def inorder(self):
        result = []

        def traverse(node):
            if node:
                traverse(node.left)
                result.append((node.key, node.data))
                traverse(node.right)

        traverse(self.root)
        return result


# ==============================
# SIMULADOR
# ==============================
def run_exercicio6():
    print("\n==============================")
    print("EXERCÍCIO 6 - SIMULADOR")
    print("==============================")

    queues = {
        'A': Queue(5),
        'B': Queue(5),
        'C': Queue(5),
        'D': Queue(5)
    }

    counters = {'A': 0, 'B': 0, 'C': 0, 'D': 0}
    time = 0
    service_order = 0

    bst = EventBST()

    events = "a b c d A B C D ! a a A # B B B B B B $ C D A"

    print("\nEventos:", events)

    for e in events.split():
        time += 1

        # SNAPSHOT
        if not e.isalpha():
            print("\n[SNAPSHOT]")
            for q in queues:
                print(f"{q}: tamanho={queues[q].size}")
            continue

        queue_name = e.upper()
        queue = queues[queue_name]

        # CHEGADA
        if e.islower():
            counters[queue_name] += 1
            client = Client(queue_name, counters[queue_name], time)

            try:
                queue.enqueue(client)
                print(f"[{time}] Chegada: {client.id}")
            except Exception as err:
                print(f"[{time}] ERRO overflow {queue_name}: {err}")

        # SAÍDA
        else:
            try:
                client = queue.dequeue()
                service_order += 1

                log = {
                    "fila": client.queue_name,
                    "ordem": service_order,
                    "entrada": client.arrival_time,
                    "saida": time
                }

                bst.insert(client.id, log)

                print(f"[{time}] Atendido: {client.id}")

            except Exception as err:
                print(f"[{time}] ERRO underflow {queue_name}: {err}")

    # RESULTADOS
    print("\n==============================")
    print("CLIENTES ATENDIDOS (ORDENADO)")
    print("==============================")

    for key, data in bst.inorder():
        print(key, data)

    # BUSCA
    print("\nBusca exemplo:")
    result = bst.search("A1")
    print("A1 →", result)


# ==============================
# EXECUÇÃO
# ==============================
if __name__ == "__main__":
    print("Iniciando exercício 6...")
    run_exercicio6()