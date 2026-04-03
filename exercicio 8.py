# =====================================================
# EXERCÍCIO 8 - PROGRAMAÇÃO DINÂMICA
# =====================================================

# Problema: troco mínimo (min_coins)

# ==============================
# ÁRVORE DE SUBPROBLEMAS
# ==============================
class SubproblemNode:
    def __init__(self, state):
        self.state = state
        self.children = []


# ==============================
# HASH SIMPLES (memoization)
# ==============================
class SimpleHash:
    def __init__(self):
        self.table = {}

    def put(self, key, value):
        self.table[key] = value

    def get(self, key):
        return self.table.get(key, None)

    def contains(self, key):
        return key in self.table


# ==============================
# RECURSIVO (SEM MEMO)
# ==============================
def min_coins_recursive(amount, coins, counter):
    counter["calls"] += 1

    node = SubproblemNode(amount)

    if amount == 0:
        return 0, node

    if amount < 0:
        return float('inf'), node

    best = float('inf')

    for coin in coins:
        res, child = min_coins_recursive(amount - coin, coins, counter)
        node.children.append(child)
        best = min(best, 1 + res)

    return best, node


# ==============================
# COM MEMOIZATION
# ==============================
def min_coins_memo(amount, coins, memo, counter):
    counter["calls"] += 1

    if memo.contains(amount):
        return memo.get(amount)

    if amount == 0:
        return 0

    if amount < 0:
        return float('inf')

    best = float('inf')

    for coin in coins:
        res = min_coins_memo(amount - coin, coins, memo, counter)
        best = min(best, 1 + res)

    memo.put(amount, best)
    return best


# ==============================
# CONTAR SUBPROBLEMAS DISTINTOS
# ==============================
def count_unique_subproblems(node, visited=None):
    if visited is None:
        visited = set()

    if node.state in visited:
        return 0

    visited.add(node.state)

    total = 1
    for child in node.children:
        total += count_unique_subproblems(child, visited)

    return total


# ==============================
# BUSCA NA ÁRVORE
# ==============================
def search_subproblem(node, target):
    if node.state == target:
        return True

    for child in node.children:
        if search_subproblem(child, target):
            return True

    return False


# ==============================
# EXECUÇÃO
# ==============================
def run_exercicio8():
    print("\n==============================")
    print("EXERCÍCIO 8 - PROGRAMAÇÃO DINÂMICA")
    print("==============================")

    coins = [1, 3, 4]
    amount = 10

    # ==========================
    # SEM MEMO
    # ==========================
    counter_rec = {"calls": 0}

    result, tree = min_coins_recursive(amount, coins, counter_rec)
    unique = count_unique_subproblems(tree)

    print("\n--- SEM MEMO ---")
    print("Moedas:", coins)
    print("Valor:", amount)
    print("Resultado:", result)
    print("Chamadas recursivas:", counter_rec["calls"])
    print("Subproblemas únicos:", unique)

    # ==========================
    # COM MEMO
    # ==========================
    counter_memo = {"calls": 0}
    memo = SimpleHash()

    result_memo = min_coins_memo(amount, coins, memo, counter_memo)

    print("\n--- COM MEMO ---")
    print("Resultado:", result_memo)
    print("Chamadas recursivas:", counter_memo["calls"])

    # ==========================
    # BUSCA NA ÁRVORE
    # ==========================
    print("\n--- BUSCA NA ÁRVORE ---")
    print("Estado 5 existe?", search_subproblem(tree, 5))


# ==============================
# EXECUÇÃO AUTOMÁTICA
# ==============================
if __name__ == "__main__":
    print("Iniciando exercício 8...")
    run_exercicio8()